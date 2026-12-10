> [[index|Wiki]] | [[summary|Summary]]

# llm-wiki · GitHub — Digest

## 1. [[wiki/01-karpathy-llm-wiki-idea|Karpathy's LLM Wiki idea]]

**In one sentence:** Instead of re-retrieving chunks from raw documents on every question (RAG), let an LLM incrementally build and maintain a persistent, interlinked markdown wiki, so knowledge is compiled once, kept current, and compounds with every source and question.
### Key points
- Standard RAG (NotebookLM, ChatGPT file uploads) has the LLM "rediscovering knowledge from scratch on every question", so nothing accumulates, even for questions that need synthesis across five documents.
- The wiki is a persistent, compounding artifact: cross-references already exist, contradictions are already flagged, and the synthesis already reflects everything read.
- The human sources, explores and asks questions; the LLM does all writing and maintenance. Analogy: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."
- Architecture has three layers: immutable raw sources, the LLM-owned wiki of markdown files, and a schema document (e.g. CLAUDE.md or AGENTS.md) that makes the LLM a disciplined wiki maintainer.
- Three operations: ingest (one source may touch 10-15 wiki pages), query (good answers are filed back as new pages), and lint (health checks for contradictions, stale claims, orphans, missing pages).
- Two special files: index.md (content catalog, read first on queries; works at ~100 sources and ~hundreds of pages without embedding RAG) and log.md (append-only chronological record with parseable prefixes).
- Optional CLI tools: qmd, a local on-device markdown search engine with hybrid BM25/vector search and LLM re-ranking, offering both a CLI and an MCP server.
- The wiki is just a git repo of markdown files, giving version history, branching and collaboration for free.

## 2. [[wiki/02-why-this-works|Why this works]]

**In one sentence:** An LLM-maintained wiki works because the real cost of a knowledge base is bookkeeping, which LLMs do at near-zero cost, leaving humans to curate, question and think. The chunk also carries the gist's closing note and the first comments (sidleo, securityguy, FERRSTUDIO, gowtham0992).
### Key points
- The tedious part of a knowledge base is bookkeeping (cross-references, current summaries, flagging contradictions, consistency across dozens of pages), not reading or thinking.
- Humans abandon wikis because the maintenance burden grows faster than the value; LLMs don't get bored, don't forget cross-references, and can touch 15 files in one pass.
- Division of labour: the human curates sources, directs analysis, asks good questions and thinks about meaning; the LLM does everything else.
- The idea resembles Vannevar Bush's Memex (1945): a private, actively curated store with associative trails between documents. What Bush couldn't solve was who does the maintenance.
- The document is deliberately abstract: directory structure, schema, page formats and tooling are all optional and modular, to be instantiated together with your LLM agent.
- Comment (sidleo): an implementation using strict OKF v0.2 pages and per-directory write rules (AGENTS.md says which concept types need human confirmation; unconfirmed writes are marked unverified).
- Comment (securityguy): enforce formatting programmatically or via required tool parameters, expect context to fill with duplicate file versions, prefer line-number-based edit tools, and get good results without vectors using keyword search plus agent-set keyword/tool triggers.
- Comment (gowtham0992): "Link 3.0" adds non-English recall (CJK bigrams, accent folding), `lnk stale` for memories outliving code, precision reporting (0.3086 top-1 precision, 117x a whole-store dump's 0.26%), and a declined usage-aware ranking.

## 3. [[wiki/03-stale-check-in-a-repo|Stale check, from inside a repo]]

**In one sentence:** A `lnk stale` release note for the "link" memory tool (plain-file memory, no LLM, no network code) opens a comment thread where users ask for OpenCode support for the LLM-wiki pattern and others pitch their own implementations (Curated Thoughts, LLMWikiNG, Synapse MCP).
### Key points
- The `lnk stale` post (link v3.0.0) restates four guarantees: every memory is a plain file you can open, nothing durable lands without review, no LLM sits in the memory layer, and CI blocks network code in the runtime.
- The post links release notes, repo (gowtham0992/link), a site, PyPI (`link-mcp`), the MCP registry, and a benchmarks file (`benchmarks/RESULTS.md`).
- chimezie (Sep 17, 2026) calls the pattern "a very powerful paradigm and architectural style" and asks whether an existing OpenCode implementation can be extended, to avoid reinventing the wheel.
- equationalapplications (Sep 18, disclosed as author) answers with Curated Thoughts: MIT-licensed desktop app (Linux, macOS, Windows) with a Karpathy-style LLM wiki over a plain-markdown vault, backed by a local SQLite "brain". Version 2.12 of its MCP server (`curated-thoughts-mcp`) exposes 16 tools.
- The OpenCode integration (opencode v0.1.0) adds an `mcp` entry to the global `opencode.json` without disturbing comments, a plugin that puts a memory health snapshot in the system prompt, and three skills teaching the agent the wiki. The install script previews by default and applies only with `CT_INSTALL_EDIT=1`.
- ZeroDot1 (Sep 19) only posts an "Update" link to LLMWikiNG (github.com/ZeroDot1/LLMWikiNG); chimezie and Withylele reply with thanks.
- spasm-myelixlabs (Sep 19) pitches Synapse MCP, a codebase-specific persistent graph rewritten from Python to Elixir for speed. It adds write safety: edits are simulated in memory, every caller is checked, and the write is rolled back if it would break something.

## 4. [[wiki/04-comments-implementations-a|Gist comment: write-time conflict resolution and a graph-backed wiki]]

**In one sentence:** In a long comment (crajah, Sep 20, 2026), the author argues that an LLM wiki should resolve contradictions at write time via declared mutually exclusive predicate groups, document-order precedence and "close, never delete" edges, and should compute its index, gap detection and pending state from a graph rather than adjudicating them with LLM sweeps, backing this with LongMemEval and ECT-QA results.
### Key points
- Lint-time contradiction handling is expensive because finding a contradiction means reading both pages: quadratic in pages, repeated every sweep, with an LLM adjudicating each comparison. At write time you already hold the arriving assertion and the one it lands on, so "the cost collapses to a lookup".
- The price of write-time resolution is declaring in advance which claims are mutually exclusive, via "predicate groups" (sets of relations that cannot simultaneously hold between the same ordered pair), e.g. {generates_cash_flow, consumes_cash} and {grounds, certifies}, two of eight on company filings.
- Order by document (publication order, fiscal year, or ingest order), never by extracted dates, because models state a period only when the text happens to say so. Superseded edges are closed (marked and timestamped), never deleted. On the d'Artagnan trilogy (~645k chars), thirteen relationships were closed by a later book with no extractor-supplied dates.
- Two clocks are needed: valid time (when a fact held in the world) and belief time (when the system came to hold it), so reproducing a past answer is a query parameter.
- On LongMemEval (499 of 500 instances), the system scores 94.0% overall vs Zep's 71.2% (temporal-reasoning 96.2% vs 62.4%; knowledge-update 94.9% vs 83.3%); a full-context baseline scores 60.2%. Carrying validity periods through to synthesis is worth +38.4 points on temporal-reasoning and +16.3 on knowledge-update.
- On ECT-QA (six companies, sixteen quarters each) it scores 0.807 Correct vs 0.599 for TG-RAG and 0.406/0.405 for LightRAG and GraphRAG.
- Write-path gates reject rather than repair: no placeholder structure, vague predicates, pronominal or conjunctive entity names, bare quantities as entities, or inverted predicates to express denial. Failing a chunk loudly beats a placeholder that silently poisons the store.
- The index, gap detection and "pending ingest" become computed rather than adjudicated: a recursively clustered graph generates a nested index, query telemetry counts coverage gaps, and a token-budget assembler that drops oversized passages hides failures that cost eight points of LongMemEval accuracy.

## 5. [[wiki/05-comments-implementations-b|Gist Comments: Community Implementations and Lessons (Part B)]]

**In one sentence:** Commenters on the llm-wiki gist (Sep 21–23, 2026) report real-world uses (a mobile-app project wiki, a Telegram capture bot, codebase and mind-map extensions) and hard-won lessons that the difficult part is not retrieval but making the agent actually consult the wiki and keeping compiled memory trustworthy.
### Key points
- **kaimys** used the wiki to build a mobile app: tickets were first synced in via MCP, later dropped entirely in favour of the wiki; Gemini meeting transcripts were turned into notes by an agent that could reference and update tickets, and it drafted meeting agendas from unanswered questions in open tickets. They added ADRs and release notes ("The more we added, the more useful the wiki became") and open-sourced a Kanban/release board as the Obsidian plugin "dispatch".
- **orcosto-lab** (a ~15-page wiki, Claude and Codex writing to it) audited 9 real sessions and found the wiki was read at session start but not mid-task; in 2 sessions the agent re-diagnosed from scratch a failure that already had a written lesson. Retrieval was fine; the lookup never happened.
- Their fix 1: a schema rule — when an external tool fails with a recognizable error signature and the first hypothesis didn't fix it, check the wiki before a second hypothesis. It is a rule, not a hook, so it can still be skipped.
- Their fix 2: for MCP servers they own, put a one-line `LESSON:` prefix into the tool description, since it is loaded every session and read right before the call. Limits: only works for tools you control, and each line costs tokens every session, so it is reserved for lessons that already caused a real failure.
- **XBlueSky** (Cortexes) argues the hard part is making compiled memory trustworthy: capture pipelines should fail open (a payload drift silently produced unusable records for two weeks), provenance/identity is hard (cross-repo prefix snapshots; whitespace around a marker changed hashes; validated against 1,174 real Raws), and a BM25-only hit ranked #1 but showed `score: 0.0`, which the agent read as low confidence.
- **mohitagw15856** built a Telegram capture bot in front of the wiki; fixed table headers are "the whole trick", one small typed call per capture beats prose prompting, timestamps use send time, and a self-editing pinned "Today" message helped daily use most.
- Other contributions: giodra96's "Project Wiki" for codebases, learnopengles' mind-map extension, equationalapplications' suggestion to use Jev/OpenJev (a non-LLM classifier) to build a knowledge graph from a fixed ontology, and Roylin1003's "knowledge twin" write-up.
- **oefi** asked whether anyone ran benchmarks to verify the "Why this works" claims; the only reply (plantdaddy99, by email) was "Ifthey didnt they should, why dont you". The chunk shows no benchmark results.

## 6. [[wiki/06-comments-implementations-c|sqz: Pre-Injection Context Compression for Coding Agents (Gist Comment, Part C)]]

**In one sentence:** A gist commenter (ojuschugh1, Sep 23, 2026) presents sqz, a deterministic single-binary Rust tool that compresses coding-agent tool output before it enters the context window, saving about 24.7% of tokens on average (up to 92–96% on repeated output) while leaving source code, stack traces and secrets untouched.
### Key points
- sqz targets the fact that coding agents spend most input tokens on tool output (build logs, test runs, git status, repeated file reads), which goes into the context raw and is re-sent every turn.
- Real session stats: 3,003 compressions, 178,442 tokens saved, 24.7% average reduction, up to 92% on output the model already has.
- Per-command formatters keep what the agent acts on (failing test, assertion, file:line); anything already in context becomes a short reference (about 13 tokens, e.g. `§ref:…§`).
- Worked example: 5,690 tokens without sqz vs 4,151 with it (27% saved, nothing dropped); `cat auth.py` stays 4,000 tokens because source is served in full, while `cargo test` with one failure drops from 1,200 to 120.
- Source code, stack traces and secrets pass through at 0% compression ("safe mode"); the quality benchmark kept 100% of agent-critical facts.
- It is a single Rust binary, deterministic, with no LLM calls, works offline, and every compressed result can be recovered byte-exact with `sqz expand`.
- Honest caveat from the author: a user counting 92 of their own Claude Code sessions found identical whole-file re-reads in only 1 of 542 reads and line-range re-reads in 8.4%, so real repeats are mostly unchanged command output, line ranges and files re-read after small edits.
- It integrates via a PreToolUse hook (Claude Code, Cursor, Windsurf, Cline, Copilot CLI), a BeforeTool hook (Gemini CLI), a plugin (OpenCode), or guidance plus an MCP server (Kiro, Codex, Zed), and `sqz-mcp` can proxy any MCP server.

## 7. [[wiki/07-compress-any-mcp-server|Compress Any MCP Server]]

**In one sentence:** The sqz README (posted as a gist comment) describes `sqz-mcp`, a proxy that wraps any stdio MCP server to compress tool results and tool descriptions reversibly, plus the sqz CLI, dedup, savings stats, "honest accounting" of cost and regret, formatters, and privacy guarantees.
### Key points
- `sqz-mcp proxy` sits between the agent and any stdio MCP server; tool results go through the full sqz pipeline (dedup refs on repeats, safe mode for stack traces and secrets, error results untouched).
- Everything is reversible: the proxy injects an `sqz_expand` tool so the agent can recover any original byte-exact.
- `--lazy-tools` shortens every tool description to one sentence and injects `sqz_tool_help` to serve full docs on demand; some MCP servers spend 10-40k tokens on `tools/list` alone.
- Dedup: byte-identical output the model already has becomes a 13-token reference (`§ref:HASH§`); refs are only served while the original is in context (30-minute window, tunable via `SQZ_REF_TTL_SECS`, reset on compaction).
- Token reduction is not automatically billed-cost reduction: with prompt caching most context re-transmits at ~90% discount, and over-compression costs extra turns (arXiv:2607.12161). `sqz stats --cost` assumes cache write ×1.25 once and cache read ×0.10 per later turn.
- Regret signals: quick re-runs (byte-identical output within 2 minutes) and ref expands are proxies for "compression dropped something the model needed."
- Design avoids known failure modes: compression is deterministic and query-agnostic (never invalidates prompt caches), only new tool output is touched, piped/redirected commands are never intercepted, and a 16-token net-win gate skips compressions that would not pay for their own markers.
- Privacy: zero telemetry, fully offline, all processing and stats local (SQLite at `~/.sqz/sessions.db`).

## 8. [[wiki/08-comments-implementations-d|Gist Comments, Part D: Curated Thoughts Classifier and the sqz README]]

**In one sentence:** Two gist comments are captured here: a short pitch to use a cheap "system one" classifier (Jev or OpenJev) to label LLM Wiki node types via Curated Thoughts, and a long emailed comment reproducing the README of sqz, a context-compression tool that cut tokens by 24.7% on average across 3,003 real compressions.
### Key points
- The first comment suggests using a fast, low-priced, general-purpose "system one type classifier" like Jev or OpenJev to classify LLM Wiki node types in a knowledge graph, using the Curated Thoughts project (github.com/equationalapplications/curated-thoughts).
- The second comment is an emailed reply (plantdaddy99, Sep 24, 2026, quoting Ojus Chugh's Sep 23, 2026 comment) that promotes sqz (github.com/ojuschugh1/sqz), a "pre-injection context compression and session deduplication" tool for AI coding agents.
- sqz's premise: coding agents spend most input tokens on tool output (build logs, test runs, git status, repeated file reads), and all of it goes into the context window raw and is re-sent on every turn.
- Real session stats: 3,003 compressions, 178,442 tokens saved, 24.7% average reduction, up to 92% on output the model already has; source code, stack traces and secrets pass through untouched (0% by construction).
- Worked example: 5,690 tokens without sqz vs 4,151 with it (27% saved, nothing dropped); `cargo test` with one failure drops from 1,200 to 120 tokens, and a repeated line-range read from 330 to 18.
- Session-level deduplication returns references (about 13 tokens) for content already in context: unchanged `git status` 155 to 13 (92%), lines 41-80 of a file 305 to 16 (95%), identical `cargo test` output 303 to 13 (96%).
- The README is candid about what actually repeats: in 92 counted Claude Code sessions, identical whole-file re-reads were 1 of 542 reads, and line-range re-reads 8.4%.
- sqz is a single Rust binary, deterministic, with no LLM calls, works offline, and every compressed result can be recovered byte-exact with `sqz expand`.

## 9. [[wiki/09-install-and-usage-commands|sqz Install, Architecture and CLI Reference]]

**In one sentence:** A gist comment documents the sqz context-compression tool: how `sqz init` installs hooks (project or global scope, per agent, or by hand), how a PreToolUse hook compresses shell output (e.g. 85% smaller), which tools are supported, how `sqz-mcp` proxies any MCP server, the full CLI, and how to work around dedup refs.
### Key points
- `sqz init` writes hooks to the project (`.claude/settings.local.json`); `sqz init --global` writes to `~/.claude/settings.json` (user scope), so the hook fires in every Claude Code session, and existing permissions, env, statusLine and unrelated hooks are merged, not overwritten.
- `sqz doctor` checks the whole chain (binary, database, shell hook, detected vs actually routed clients, recent compression) and prints a fix for each gap.
- `sqz discover --replay` replays local Claude Code/Kiro transcripts, computed locally with nothing uploaded; the sample shows 24 sessions, 43 tool outputs, 116,598 tokens original vs 92,560 compressed, an estimated 24,038 avoidable tokens (20.6%).
- sqz installs a PreToolUse hook that intercepts bash commands before the AI tool runs them; the example `git status` output is "85% smaller". It compresses shell output (45+ per-command formatters), JSON, logs and test output, but stack traces, error messages and secrets go to safe mode (0% compression).
- `sqz-mcp proxy` wraps any stdio MCP server, compresses tool results, and injects `sqz_expand` so the agent can recover originals byte-exact; `--lazy-tools` shortens tool descriptions (some servers spend 10-40k tokens on `tools/list` alone).
- Dedup returns a compact `§ref:HASH§` token for repeated content; some models (e.g. GLM 5.1) cannot parse it and loop, so there are escape hatches: `sqz expand`, `--no-cache`, `SQZ_NO_DEDUP=1`, `SQZ_REF_TTL_SECS`.
- `--only` and `--skip` limit which agent configs are written and cannot be combined; manual install exists for OpenCode to preserve comments in `opencode.jsonc`.

## 10. [[wiki/10-sqz-mcp-tools-list|sqz-mcp: Recall, Stats, Honest Cost Accounting and How Compression Works]]

**In one sentence:** This gist comment (the tail of the sqz README, posted under Karpathy's llm-wiki gist) describes how sqz lets agents search past tool output (`sqz recall`), measures its own token savings and "regret" honestly, compresses command output with six deterministic stages, and keeps everything local in SQLite.
### Key points
- Everything flowing through sqz is indexed locally in SQLite FTS5; `sqz recall "connection refused"` (also the `sqz_recall` MCP tool) finds output the agent lost when its context compacted, so it need not re-run the command.
- `sqz stats` example: 3,003 compressions, 721,840 tokens in, 543,398 out, 178,442 saved (24.7% average reduction); cache of 43 entries, 39.1 KB.
- `sqz stats --breakdown` ranks commands by token use; in the example `dedup` saved 93% (249 calls, 45,541 in, 3,237 out), `git status` 86%, `auto` 58%, while `ls -la` saved 0%.
- Token reduction is not automatically billed-cost reduction: with provider prompt caching most context re-transmits at ~90% discount, and lossy compression costs extra turns (cited arXiv:2607.12161).
- `sqz stats --cost` models cached billing (cache write ×1.25 once, cache read ×0.10 per later turn) and prints every assumption; regret signals are quick re-runs (byte-identical output within 2 minutes) and ref expands.
- Design avoids known failure modes: deterministic, query-agnostic compression (never invalidates prompt caches), only new tool output touched, piped/redirected commands never intercepted, and a 16-token net-win gate.
- Compression has six stages: per-command formatters (45+ commands, 12 ecosystems), table compactor, structural summaries (~70% reduction), SHA-256 dedup cache (13-token reference), JSON pipeline with TOON encoding, and safe mode (0% compression for stack traces, secrets, migrations).
- Privacy: zero telemetry, fully offline, all processing local; the data lives in `~/.sqz/sessions.db` (overridable with `SQZ_DB_PATH`). Licence is Elastic License 2.0.

## 11. [[wiki/11-obelyth-cortex-quote-checking|Obelyth Cortex v2.0.2: Quote Checking Against Git Commits]]

**In one sentence:** A comment on Karpathy's LLM-wiki gist presents Obelyth Cortex v2.0.2, an MCP server over a private Git repo of Markdown that checks, with no model involved, that every quote in an answer exists in the cited note at that commit, followed by a short thread asking how this differs from the IWE tool.
### Key points
- The stated hard part of an LLM-maintained wiki is trusting what it tells you later; Cortex adds a check with no model in it that confirms each quote is in the cited note at that commit.
- Cortex stores the wiki as Markdown in a private GitHub repo: every note write is a commit, INDEX.md rebuilds, and captures land in a daily log.
- Queries work as `brain_ask` answers followed by quote checking; quotes from retracted passages come back SUPERSEDED.
- Lint flags stale stamps, superseded links and secret-shaped text; guests can only ask and propose, and nothing they send is committed until the owner accepts it.
- A known past bug: a note could forge a file boundary and earn VERIFIED for a fabricated answer; the fix is that the reader now cites an opaque per-commit tag, never a path (`lib/ask.ts`).
- Write path is "refuse rather than repair": an oversized capture is refused, never truncated, and a capture returns its commit SHA; the model is told never to claim a save without one.
- Passing tests grew from 439 at v1.0.0 (Aug 11) to 3,068 at v2.0.2 (Oct 1); 139 database tests run separately against real Postgres and Valkey, and a single skip fails the release.
- Releases are attested tarballs, self-hosted under AGPL-3.0, starting blank; a commenter notes IWE can implement the same pattern but structural checks do not verify factual accuracy.

## The argument in five moves

1. Karpathy proposes replacing per-question RAG with an LLM-built, persistent, interlinked markdown wiki made of raw sources, wiki pages and a schema, run through ingest, query and lint ([[wiki/01-karpathy-llm-wiki-idea|page 1]]).
2. The reason it works is economic: the real cost of a knowledge base is bookkeeping, which LLMs do almost for free, so humans can curate and think ([[wiki/02-why-this-works|page 2]]).
3. Commenters spread the pattern to new tools and agents, from `lnk stale` and OpenCode requests to Curated Thoughts and Synapse MCP ([[wiki/03-stale-check-in-a-repo|page 3]]).
4. Practitioners push on trust: resolve conflicts at write time, treat model output as untrusted, compute rather than adjudicate, and make sure the agent actually consults the wiki ([[wiki/04-comments-implementations-a|page 4]], [[wiki/05-comments-implementations-b|page 5]]).
5. A second thread attacks token cost: sqz compresses tool output and MCP traffic before it enters context, with honest accounting of savings and regret ([[wiki/06-comments-implementations-c|6]], [[wiki/07-compress-any-mcp-server|7]], [[wiki/08-comments-implementations-d|8]], [[wiki/09-install-and-usage-commands|9]], [[wiki/10-sqz-mcp-tools-list|10]]).
6. A third thread attacks verification: Obelyth Cortex checks, with no model involved, that every quoted passage exists in the cited note at a given commit ([[wiki/11-obelyth-cortex-quote-checking|page 11]]).
