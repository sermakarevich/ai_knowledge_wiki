> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Why this works
**In one sentence:** An LLM-maintained wiki works because the real cost of a knowledge base is bookkeeping, which LLMs do at near-zero cost, leaving humans to curate, question and think. The chunk also carries the gist's closing note and the first comments (sidleo, securityguy, FERRSTUDIO, gowtham0992).

## Key points
- The tedious part of a knowledge base is bookkeeping (cross-references, current summaries, flagging contradictions, consistency across dozens of pages), not reading or thinking.
- Humans abandon wikis because the maintenance burden grows faster than the value; LLMs don't get bored, don't forget cross-references, and can touch 15 files in one pass.
- Division of labour: the human curates sources, directs analysis, asks good questions and thinks about meaning; the LLM does everything else.
- The idea resembles Vannevar Bush's Memex (1945): a private, actively curated store with associative trails between documents. What Bush couldn't solve was who does the maintenance.
- The document is deliberately abstract: directory structure, schema, page formats and tooling are all optional and modular, to be instantiated together with your LLM agent.
- Comment (sidleo): an implementation using strict OKF v0.2 pages and per-directory write rules (AGENTS.md says which concept types need human confirmation; unconfirmed writes are marked unverified).
- Comment (securityguy): enforce formatting programmatically or via required tool parameters, expect context to fill with duplicate file versions, prefer line-number-based edit tools, and get good results without vectors using keyword search plus agent-set keyword/tool triggers.
- Comment (gowtham0992): "Link 3.0" adds non-English recall (CJK bigrams, accent folding), `lnk stale` for memories outliving code, precision reporting (0.3086 top-1 precision, 117x a whole-store dump's 0.26%), and a declined usage-aware ranking.

---

## Why this works
"The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping. Updating cross-references, keeping summaries current, noting when new data contradicts old claims, maintaining consistency across dozens of pages."

"Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored, don't forget to update a cross-reference, and can touch 15 files in one pass. The wiki stays maintained because the cost of maintenance is near zero."

"The human's job is to curate sources, direct the analysis, ask good questions, and think about what it all means. The LLM's job is everything else."

| Role | Responsibility |
|---|---|
| Human | Curate sources, direct analysis, ask good questions, think about meaning |
| LLM | All the rest (bookkeeping, cross-references, summaries, consistency) |

### Link to the Memex
Related in spirit to Vannevar Bush's Memex (1945): a personal, curated knowledge store with associative trails between documents. Bush's vision was closer to this than to what the web became: private, actively curated, with connections as valuable as the documents. "The part he couldn't solve was who does the maintenance. The LLM handles that."

## Note
The document "is intentionally abstract. It describes the idea, not a specific implementation." Everything is optional and modular. Examples: text-only sources need no image handling; a small wiki may need only the index file, no search engine; you may want plain markdown pages instead of slide decks, or different output formats. The right way to use it is to share it with your LLM agent and instantiate a fitting version together. "The document's only job is to communicate the pattern. Your LLM can figure out the rest."

## Comments
### sidleo (Sep 15, 2026)
Maintains an MIT implementation (github.com/sidleo/llm-wiki) following the ingest / query / lint + index / log operations. It pins down two things the gist leaves open:
- **Format is a spec:** pages are strictly OKF v0.2 (type-required frontmatter, no custom fields), so bundles stay readable by any tool.
- **Write rules per directory:** each directory's AGENTS.md says which concept types need human confirmation; anything written without it is marked unverified. Reading a page surfaces backlinks; lint treats a broken link as unwritten knowledge to file, not an error.
- One core library, three hosts (DSH plugin / pi extension / skill + CLI), plus Git and cloud-drive sync.
- Closing remark: "the format is easy to get right, the write gate is where it gets contentious."

### securityguy (Sep 15, 2026)
Lessons from designing memory for long-running agents:
- **Enforce formatting:** models differ in following date headers, types, statuses. Add fields programmatically (e.g. current date) or make them required tool parameters.
- **Context hygiene:** markdown is fine if the context engine ejects old/duplicate copies; repeated read/change/append cycles fill context with multiple versions of one file.
- **Editing tools:** byte-oriented tools are inefficient for md; exact-match search/replace suffers from encodings, line breaks and duplicate versions, causing thrashing and token burn. "Line-number-based tools seem to work best."
- **Retrieval without vectors:** combine (a) basic keyword search, (b) LLM-set keywords that trigger a RAG-like context addition, (c) LLM-set tool names/prefixes that do the same. Example: an email-triage agent pulls relevant data automatically when an email MCP tool is used; a weather agent pulls presentation preferences when it fetches a forecast. Not claimed better than vectors, but needs no vector database or embeddings server.
- **Periodic scans:** models sometimes fail to record memory or leave conflicting entries, so copies of messages are kept temporarily and periodically processed to extract missing information and resolve conflicts.

### FERRSTUDIO (Sep 16, 2026)
A plug for their own implementation (github.com/ChavesLiu/second-brain-skill) with a dismissive claim about Karpathy's version ("The one from Karpathy is a feather."); no technical content.

### gowtham0992 (Sep 17, 2026) — "Link 3.0 is out"
Link: local memory for AI agents, plain Markdown, review-gated writes, no LLM in the memory layer, one store shared across Claude Code, Codex, Cursor, Kiro, Windsurf, Zed, VS Code, Copilot, Gemini.

| Feature | Detail |
|---|---|
| Non-English recall | Old tokenizer split on `[^a-z0-9]+`, producing zero tokens for non-Latin scripts. Now CJK-style character bigrams (Lucene CJKAnalyzer approach), accent folding, Indic combining marks kept. Filenames also slugged non-Latin titles to nothing (every such memory became memory.md; a second was refused as duplicate). All nine LoCoMo figures unchanged across 1,536 third-party queries. |
| `lnk stale` | Lists memories naming files git no longer has, with successor path if git recorded a rename. Flags only paths missing now and tracked before. Read-only. 0 false flags across 108 path references; every probed deletion detected; eval fails CI if either moves. |
| Precision reporting | Whole-store dump carries 0.26% signal; Link's top-1 on the fast tier reaches 0.3086 precision, 117x, with a published recall cost. Evidence sets average 1.53 turns, so precision@10 cannot exceed 0.152; R-precision reported as k-independent figure. |
| Declined: usage-aware ranking | Four formulations (additive frequency, tiebreak-only, recency decay at 7–30 day half-life, MMR) measured; none ship. Recency worst: old half lost 0.0510, fresh half gained 0.0204. Reason: those policies suit episodic streams, while Link stores durable constraints. |
| `lnk ingest` | From @jakobtfaber. Plan-first: hashed provenance manifests, temp-directory staging, validation before promotion, explicit --replace-unmanaged and --prune gates. Imports go to the wiki, never memory. |
| LinkBar 1.4 | Fixes: health probes froze popover (now concurrent, off main thread), inbox showed only five items (now scrolls), workspace settable in Settings. Adds a Status row running `lnk stale` with a menu-bar amber dot. |

Install commands given: `brew install --cask gowtham0992/link/linkbar` then `lnk setup` (macOS); `brew install gowtham0992/link/link` then `lnk setup` (CLI/Linux); `brew upgrade && lnk setup` (upgrade).

**Covers:** "Why this works" section, the closing "Note", and gist comments from sidleo, securityguy, FERRSTUDIO and gowtham0992 (Sep 15–17, 2026)
