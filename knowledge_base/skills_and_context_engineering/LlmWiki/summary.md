# llm-wiki · GitHub

**Article:** [llm-wiki · GitHub](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) — GitHub Gist by Andrej Karpathy, Apr 4, 2026 (comments through Oct 2026)

## Human Readable TL;DR

Most AI document tools work like a student who re-reads the whole textbook before every exam question. Karpathy's idea is to have the AI write and keep up a personal wiki instead, like a tidy set of study notes that gets better every time you add a source or ask a question. You choose what to read and what to ask; the AI does the boring filing, cross-linking and fact-checking. The comment thread then shows people building real versions of this, and finding that the hard parts are getting the AI to actually look at its notes and trusting what the notes say.

## TL;DR

The gist proposes an "LLM Wiki": instead of retrieving raw chunks per question (RAG), an LLM incrementally builds and maintains a persistent, interlinked markdown wiki of three layers (immutable raw sources, LLM-owned wiki pages, a schema file such as CLAUDE.md), with three operations (ingest, query, lint) and two special files (index.md and log.md). It works because the real cost of a knowledge base is bookkeeping, which LLMs do at near-zero cost. The roughly 10 comment pages add implementations and lessons: write-time conflict resolution with graph-backed indexes (94.0% on LongMemEval vs 71.2% for Zep), the finding that agents often fail to consult the wiki rather than fail to retrieve from it, quote-checking with no model in the loop (Obelyth Cortex), and token compression of tool output (sqz, 24.7% average saving).

---

## Problem & Motivation

Standard RAG tools such as NotebookLM or ChatGPT file uploads make the model rediscover knowledge from scratch on every question. Nothing accumulates, even when a question needs synthesis across five documents. Human-kept wikis fail for a different reason: the maintenance burden (updating cross-references, keeping summaries current, flagging contradictions) grows faster than the value, so people abandon them. The gist asks what changes if the maintenance is handed to an LLM that does not get bored, does not forget a cross-reference, and can touch about 15 files in one pass.

## Main Original Ideas

1. **A persistent, compounding wiki instead of per-query retrieval.** Knowledge is compiled once into markdown pages, so cross-references already exist, contradictions are already flagged, and synthesis already reflects everything read. Good query answers are filed back as new pages. The analogy given is: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."

2. **Three layers.** Raw sources stay immutable, the wiki is owned and written by the LLM, and a schema document (CLAUDE.md or AGENTS.md) turns the LLM into a disciplined maintainer instead of a generic chatbot.

3. **Ingest, query, lint.** One new source may touch 10-15 pages. Queries read the index first. Lint passes look for contradictions, stale claims, orphan pages and missing pages.

4. **index.md and log.md.** The index is a content catalogue that works at about 100 sources and hundreds of pages without any embedding search. The log is append-only with parseable prefixes. Optional tooling such as qmd (local hybrid BM25/vector search with an MCP server) can be added, and the wiki is just a git repo, so history and collaboration come free.

5. **Division of labour, descended from Memex.** The human curates sources, asks questions and thinks about meaning; the LLM does everything else. The gist ties this to Vannevar Bush's 1945 Memex, whose unsolved problem was who does the maintenance. It is intentionally abstract, leaving structure and tooling to be worked out with your own agent.

6. **Community extensions.** Commenters add write-time conflict resolution with "close, never delete" edges and two clocks (valid time and belief time), schema rules and `LESSON:` tool-description prefixes to force the agent to look things up, deterministic quote verification against a commit, and pre-injection compression of tool output.

## Key Findings

The gist itself reports no benchmarks, and one commenter asked whether the "Why this works" claims were ever tested; the only reply was dismissive and no results appear. The numbers come from commenters and are self-reported. One commenter (crajah) says a graph-backed wiki with write-time conflict resolution scores 94.0% on LongMemEval (499 of 500 instances) against Zep's 71.2%, with temporal reasoning at 96.2% vs 62.4% and a full-context baseline at 60.2%. On ECT-QA it reports 0.807 Correct vs 0.599 for TG-RAG. They also report that a token-budget assembler that silently drops oversized passages cost eight points of accuracy.

A different lesson came from orcosto-lab, who audited 9 real sessions on a roughly 15-page wiki: the agent read it at session start but not mid-task, and in 2 sessions re-diagnosed a failure that already had a written lesson. Retrieval was fine; the lookup never happened. XBlueSky found that trust is the hard part: a capture pipeline that failed silently produced unusable records for two weeks, and a BM25-only hit ranked first but displayed `score: 0.0`, which the agent read as low confidence. Gowtham0992's `lnk stale` reports 0.3086 top-1 precision, 117x that of a whole-store dump.

On cost, sqz reports 3,003 compressions, 178,442 tokens saved and a 24.7% average reduction (up to 92-96% on repeated output), with source code, stack traces and secrets left untouched. Its own README is candid that identical whole-file re-reads were only 1 of 542 reads in 92 counted sessions, and that token savings are not billed savings once prompt caching gives about a 90% discount. Obelyth Cortex went from 439 passing tests at v1.0.0 to 3,068 at v2.0.2, and fixed a bug where a note could forge a file boundary and earn VERIFIED for a fabricated answer.

## Suggestions & Future Directions

The gist leaves schema, page formats and tooling open for each reader to adapt. Commenters suggest enforcing formatting programmatically rather than by prompt, failing loudly on bad writes instead of repairing them, and capturing in fail-open pipelines. They also suggest putting reminders where the agent cannot miss them (schema rules, tool descriptions), and computing the index, gap detection and pending state from a graph instead of LLM sweeps. Other ideas are a cheap non-LLM classifier such as Jev/OpenJev to type knowledge-graph nodes, OpenCode support, and codebase-specific graphs with write safety checks. Open questions remain: independent benchmarks of the core claims, and whether structural checks such as quote verification can ever confirm that an answer is factually right.

## Authors & Institutions

The gist is by Andrej Karpathy, published on GitHub Gist. The comment pages quote many independent contributors, including crajah, kaimys, orcosto-lab, XBlueSky, mohitagw15856, gowtham0992 (link / `lnk`), equationalapplications (Curated Thoughts), spasm-myelixlabs (Synapse MCP), ojuschugh1 (sqz) and the Obelyth Cortex author. No institutional affiliations are stated in the wiki pages.
