> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Karpathy's LLM Wiki idea

**In one sentence:** Instead of re-retrieving chunks from raw documents on every question (RAG), let an LLM incrementally build and maintain a persistent, interlinked markdown wiki, so knowledge is compiled once, kept current, and compounds with every source and question.

## Key points
- Standard RAG (NotebookLM, ChatGPT file uploads) has the LLM "rediscovering knowledge from scratch on every question", so nothing accumulates, even for questions that need synthesis across five documents.
- The wiki is a persistent, compounding artifact: cross-references already exist, contradictions are already flagged, and the synthesis already reflects everything read.
- The human sources, explores and asks questions; the LLM does all writing and maintenance. Analogy: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."
- Architecture has three layers: immutable raw sources, the LLM-owned wiki of markdown files, and a schema document (e.g. CLAUDE.md or AGENTS.md) that makes the LLM a disciplined wiki maintainer.
- Three operations: ingest (one source may touch 10-15 wiki pages), query (good answers are filed back as new pages), and lint (health checks for contradictions, stale claims, orphans, missing pages).
- Two special files: index.md (content catalog, read first on queries; works at ~100 sources and ~hundreds of pages without embedding RAG) and log.md (append-only chronological record with parseable prefixes).
- Optional CLI tools: qmd, a local on-device markdown search engine with hybrid BM25/vector search and LLM re-ranking, offering both a CLI and an MCP server.
- The wiki is just a git repo of markdown files, giving version history, branching and collaboration for free.

---

## Framing
Gist "LLM Wiki", created April 4, 2026: "A pattern for building personal knowledge bases using LLMs." It is "an idea file", designed to be copy-pasted to your own LLM agent (OpenAI Codex, Claude Code, OpenCode / Pi, etc.). It communicates the high-level idea; the agent builds the specifics in collaboration with you.

## The core idea
- RAG today: upload files, the LLM retrieves relevant chunks at query time and generates an answer. "This works, but the LLM is rediscovering knowledge from scratch on every question."
- The alternative: the LLM "incrementally builds and maintains a persistent wiki — a structured, interlinked collection of markdown files that sits between you and the raw sources."
- On a new source the LLM reads it, extracts key information and integrates it: updating entity pages, revising topic summaries, noting where new data contradicts old claims, strengthening or challenging the evolving synthesis.
- "The knowledge is compiled once and then kept current, not re-derived on every query."
- The human is "in charge of sourcing, exploration, and asking the right questions"; the LLM does summarizing, cross-referencing, filing and bookkeeping. The author keeps the LLM agent open on one side and Obsidian on the other, browsing edits in real time.

### Use cases
| Context | Description |
|---|---|
| Personal | Goals, health, psychology, self-improvement: journal entries, articles, podcast notes |
| Research | Weeks or months on a topic, building a wiki with an evolving thesis |
| Reading a book | File each chapter; pages for characters, themes, plot threads (like Tolkien Gateway) |
| Business/team | Internal wiki fed by Slack threads, meeting transcripts, project docs, customer calls; humans may review |
| Other | Competitive analysis, due diligence, trip planning, course notes, hobby deep-dives |

## Architecture
| Layer | Role |
|---|---|
| Raw sources | Curated articles, papers, images, data files. Immutable; LLM reads but never modifies. Source of truth. |
| The wiki | LLM-generated markdown: summaries, entity pages, concept pages, comparisons, overview, synthesis. LLM owns it entirely. |
| The schema | Document (CLAUDE.md / AGENTS.md) defining structure, conventions and workflows. Co-evolved by human and LLM. |

## Operations
- **Ingest.** Drop a source in and tell the LLM to process it: it reads, discusses takeaways, writes a summary page, updates the index, updates entity and concept pages, appends to the log. "A single source might touch 10-15 wiki pages." The author prefers one-at-a-time ingestion with involvement; batch ingestion with less supervision is possible. The workflow should be documented in the schema.
- **Query.** The LLM searches relevant pages and synthesizes a cited answer, as a markdown page, comparison table, Marp slide deck, matplotlib chart or canvas. "Good answers can be filed back into the wiki as new pages", so explorations compound like ingested sources.
- **Lint.** Periodic health check for: contradictions between pages, stale claims superseded by newer sources, orphan pages with no inbound links, important concepts lacking pages, missing cross-references, data gaps fillable by web search. The LLM can also suggest new questions and sources.

## Indexing and logging
- **index.md** is content-oriented: every page with a link, one-line summary, optional metadata (date, source count), organized by category. Updated on every ingest. The LLM reads it first on a query, then drills in. Works "surprisingly well at moderate scale (~100 sources, ~hundreds of pages)" without embedding-based RAG.
- **log.md** is chronological and append-only (ingests, queries, lint passes). With a consistent prefix such as `## [2026-04-02] ingest | Article Title`, it is parseable with unix tools: `grep "^## \[" log.md | tail -5` gives the last 5 entries.

## Optional: CLI tools
A search engine over wiki pages is the obvious first tool; at small scale the index suffices. qmd is a local search engine for markdown with hybrid BM25/vector search and LLM re-ranking, all on-device, with a CLI and an MCP server. A naive search script can also be vibe-coded with the LLM.

## Tips and tricks
- Obsidian Web Clipper: browser extension converting web articles to markdown for the raw collection.
- Download images locally: set Obsidian "Attachment folder path" to a fixed directory (e.g. raw/assets/) and bind "Download attachments for current file" to a hotkey (e.g. Ctrl+Shift+D). LLMs can't natively read markdown with inline images in one pass; have the LLM read the text first, then view referenced images separately.
- Graph view shows the wiki's shape: hubs and orphans.
- Marp: markdown slide format with an Obsidian plugin, for presentations from wiki content.
- Dataview: Obsidian plugin querying YAML frontmatter (tags, dates, source counts) for dynamic tables.
- "The wiki is just a git repo of markdown files."

**Covers:** the full gist text "LLM Wiki" (core idea, architecture, operations, indexing and logging, CLI tools, tips and tricks); GitHub page chrome omitted.
