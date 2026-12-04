---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: llm-wiki · GitHub

### Q1. What are the three layers of Karpathy's LLM wiki, and what are the three operations run on it?
> [!tip]- Answer
> Layers: immutable raw sources, the LLM-owned wiki of markdown files, and a schema document (like CLAUDE.md) that tells the LLM how to behave. Operations: ingest (one source may touch 10-15 pages), query (good answers get filed back as pages), and lint (checks for contradictions, stale claims, orphans). See [[wiki/01-karpathy-llm-wiki-idea|Idea]].

### Q2. How does the LLM wiki differ from standard RAG, and why does that matter?
> [!tip]- Answer
> RAG re-finds and re-reads chunks on every question, so nothing builds up. The wiki is compiled once: cross-references exist, contradictions are flagged, and synthesis already covers everything read. Knowledge compounds with each source and question. See [[wiki/01-karpathy-llm-wiki-idea|Idea]].

### Q3. Why does Karpathy say an LLM-maintained wiki works when human-maintained wikis get abandoned?
> [!tip]- Answer
> The costly part of a knowledge base is bookkeeping: cross-references, updated summaries, flagging contradictions. Humans give up as upkeep grows faster than value. LLMs do it cheaply, never get bored, and can edit 15 files in one pass, so humans only curate and think. See [[wiki/02-why-this-works|Why]].

### Q4. What did Vannevar Bush's Memex leave unsolved, and how does the gist answer it?
> [!tip]- Answer
> The Memex was a private, curated store with associative trails between documents. Bush could not solve who would do the maintenance. The gist says the LLM does it. See [[wiki/02-why-this-works|Why]].

### Q5. In the `lnk stale` thread, what did users ask for, and what did the Curated Thoughts author offer?
> [!tip]- Answer
> chimezie asked whether an existing OpenCode implementation of the pattern could be extended instead of reinventing it. The Curated Thoughts author offered a desktop app with a Karpathy-style wiki over a markdown vault, an MCP server with 16 tools, and an OpenCode integration. See [[wiki/03-stale-check-in-a-repo|Thread]].

### Q6. How does Synapse MCP protect a codebase graph when it writes?
> [!tip]- Answer
> It simulates the edit in memory and checks every caller. If the write would break something, it is rolled back. See [[wiki/03-stale-check-in-a-repo|Thread]].

### Q7. Why does crajah argue for resolving contradictions at write time rather than lint time?
> [!tip]- Answer
> Lint-time detection means reading both pages, which grows quadratically and repeats each sweep, with an LLM judging each pair. At write time you already hold the new claim and the one it lands on, so the cost becomes a lookup. The price is declaring in advance which claims are mutually exclusive (predicate groups). See [[wiki/04-comments-implementations-a|Write-time]].

### Q8. What do 'close, never delete' edges and the two clocks mean in crajah's design?
> [!tip]- Answer
> When a later document supersedes a fact, the old edge is marked and timestamped as closed, not removed. Valid time records when a fact held in the world, and belief time records when the system learned it. Together they let you reproduce a past answer as a query parameter. See [[wiki/04-comments-implementations-a|Write-time]].

### Q9. What did orcosto-lab find about why the wiki failed to help, and what two fixes were tried?
> [!tip]- Answer
> Across 9 sessions the wiki was read at session start but not mid-task, and in 2 sessions the agent re-diagnosed a problem that already had a written lesson. Retrieval worked, but the lookup never happened. Fixes: a schema rule to check the wiki before a second hypothesis, and a one-line `LESSON:` prefix in the tool description for MCP servers they own. See [[wiki/05-comments-implementations-b|Lessons]].

### Q10. What did XBlueSky's Cortexes experience show about making compiled memory trustworthy?
> [!tip]- Answer
> Capture pipelines should fail open, since a payload drift silently produced unusable records for two weeks. Provenance is hard, because whitespace changed hashes. A BM25-only hit showed `score: 0.0`, which the agent read as low confidence even though it ranked first. See [[wiki/05-comments-implementations-b|Lessons]].

### Q11. What problem does sqz target, and what does it leave untouched?
> [!tip]- Answer
> Coding agents spend most input tokens on tool output (build logs, test runs, repeated reads), which is re-sent every turn. sqz compresses that output before it enters context, saving about 24.7% on average. Source code, stack traces and secrets pass through uncompressed. See [[wiki/06-comments-implementations-c|sqz]].

### Q12. How does `sqz-mcp` reduce the cost of MCP servers, and how can the agent recover what was compressed?
> [!tip]- Answer
> `sqz-mcp proxy` wraps any stdio MCP server and compresses tool results. `--lazy-tools` shortens tool descriptions to one sentence, which matters because some servers spend 10-40k tokens on `tools/list`. It injects `sqz_expand` for byte-exact recovery and `sqz_tool_help` for full docs. See [[wiki/07-compress-any-mcp-server|MCP]].

### Q13. What do the two comments in Part D contain, and what honest caveat does the sqz README give about repetition?
> [!tip]- Answer
> One suggests using a cheap classifier like Jev or OpenJev to label wiki node types in Curated Thoughts. The other reproduces the sqz README. The README admits that in 92 Claude Code sessions, identical whole-file re-reads were only 1 of 542 reads, and line-range re-reads were 8.4%. See [[wiki/08-comments-implementations-d|Part D]].

### Q14. What is the difference between `sqz init` and `sqz init --global`, and what do you do if a model can't parse dedup refs?
> [!tip]- Answer
> `sqz init` writes hooks to the project's `.claude/settings.local.json`, while `--global` writes to `~/.claude/settings.json` so it fires in every session. Both merge with existing settings. If a model such as GLM 5.1 loops on `§ref:HASH§`, use `sqz expand`, `--no-cache`, or `SQZ_NO_DEDUP=1`. See [[wiki/09-install-and-usage-commands|Install]].

### Q15. What does `sqz recall` do, and what are the six compression stages?
> [!tip]- Answer
> `sqz recall` searches locally indexed past tool output (SQLite FTS5), so the agent can find output lost after compaction without re-running commands. The stages: per-command formatters, table compactor, structural summaries, SHA-256 dedup cache, JSON pipeline with TOON encoding, and safe mode. See [[wiki/10-sqz-mcp-tools-list|Stats]].

### Q16. Why is a token reduction not automatically a cost reduction, per the sqz docs?
> [!tip]- Answer
> With prompt caching, most context is re-sent at roughly a 90% discount, so shaving tokens saves less money. Over-compression can also cost extra turns. `sqz stats --cost` models cache write ×1.25 and cache read ×0.10, and regret signals such as quick re-runs show when compression dropped something needed. See [[wiki/10-sqz-mcp-tools-list|Stats]].

### Q17. How does Obelyth Cortex check answers, and what past bug shaped its design?
> [!tip]- Answer
> It confirms, with no model involved, that each quote exists in the cited note at that commit. Retracted passages return SUPERSEDED. A past bug let a note forge a file boundary and earn VERIFIED for a fabricated answer, so the reader now cites an opaque per-commit tag instead of a path. See [[wiki/11-obelyth-cortex-quote-checking|Cortex]].

### Q18. Evaluation: You must set up a personal LLM wiki for a team of 10. Based on the gist and comments, which safeguards would you adopt first, and which would you postpone?
> [!tip]- Answer
> Start with the basics: raw sources, wiki, schema, ingest/query/lint in a git repo, plus a schema rule to consult the wiki before re-diagnosing, and a deterministic quote or provenance check (Cortex-style) for trust. Postpone sqz-style compression, since its measured saving is about 25% and may be smaller with prompt caching, and postpone write-time predicate groups until contradictions become a real problem. Note that oefi's request for benchmarks of the 'why this works' claims went unanswered. See [[wiki/02-why-this-works|Why]] and [[wiki/05-comments-implementations-b|Lessons]].

