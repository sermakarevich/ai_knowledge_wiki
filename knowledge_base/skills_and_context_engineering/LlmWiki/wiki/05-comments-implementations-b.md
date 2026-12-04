> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Gist Comments: Community Implementations and Lessons (Part B)

**In one sentence:** Commenters on the llm-wiki gist (Sep 21–23, 2026) report real-world uses (a mobile-app project wiki, a Telegram capture bot, codebase and mind-map extensions) and hard-won lessons that the difficult part is not retrieval but making the agent actually consult the wiki and keeping compiled memory trustworthy.

## Key points
- **kaimys** used the wiki to build a mobile app: tickets were first synced in via MCP, later dropped entirely in favour of the wiki; Gemini meeting transcripts were turned into notes by an agent that could reference and update tickets, and it drafted meeting agendas from unanswered questions in open tickets. They added ADRs and release notes ("The more we added, the more useful the wiki became") and open-sourced a Kanban/release board as the Obsidian plugin "dispatch".
- **orcosto-lab** (a ~15-page wiki, Claude and Codex writing to it) audited 9 real sessions and found the wiki was read at session start but not mid-task; in 2 sessions the agent re-diagnosed from scratch a failure that already had a written lesson. Retrieval was fine; the lookup never happened.
- Their fix 1: a schema rule — when an external tool fails with a recognizable error signature and the first hypothesis didn't fix it, check the wiki before a second hypothesis. It is a rule, not a hook, so it can still be skipped.
- Their fix 2: for MCP servers they own, put a one-line `LESSON:` prefix into the tool description, since it is loaded every session and read right before the call. Limits: only works for tools you control, and each line costs tokens every session, so it is reserved for lessons that already caused a real failure.
- **XBlueSky** (Cortexes) argues the hard part is making compiled memory trustworthy: capture pipelines should fail open (a payload drift silently produced unusable records for two weeks), provenance/identity is hard (cross-repo prefix snapshots; whitespace around a marker changed hashes; validated against 1,174 real Raws), and a BM25-only hit ranked #1 but showed `score: 0.0`, which the agent read as low confidence.
- **mohitagw15856** built a Telegram capture bot in front of the wiki; fixed table headers are "the whole trick", one small typed call per capture beats prose prompting, timestamps use send time, and a self-editing pinned "Today" message helped daily use most.
- Other contributions: giodra96's "Project Wiki" for codebases, learnopengles' mind-map extension, equationalapplications' suggestion to use Jev/OpenJev (a non-LLM classifier) to build a knowledge graph from a fixed ontology, and Roylin1003's "knowledge twin" write-up.
- **oefi** asked whether anyone ran benchmarks to verify the "Why this works" claims; the only reply (plantdaddy99, by email) was "Ifthey didnt they should, why dont you". The chunk shows no benchmark results.

---

## Mobile-app development with the wiki (kaimys, Sep 21)
- Started with MCP syncing tickets into the wiki; later stopped using the ticket system and relied entirely on the wiki.
- Added automated meeting transcripts from Google Gemini; an AI agent turned them into meeting notes, referenced relevant tickets and updated them from the transcript.
- The agent drafted agendas by collecting unanswered questions from open tickets for the next release, for the next product management meeting.
- Later added automated ADRs (Architecture Decision Records) and release notes; built a Kanban board and release board, open-sourced as Obsidian plugin: https://community.obsidian.md/plugins/dispatch

## The open problem: does the agent look? (orcosto-lab, Sep 21)
Responds to @mikhashev's April question: "how does the agent know to look for something it forgot it has?" Setup: ~15 pages, Claude and Codex writing, Civil 3D automation over COM plus a few home-built MCP servers. Two partial answers, neither needing retrieval infrastructure:

| # | Answer | Mechanism | Limit |
|---|---|---|---|
| 1 | Measure whether the agent consults the wiki, not only what it retrieves | Audit of 9 real sessions; added schema trigger: recognizable tool-error signature + first hypothesis failed → check wiki before a second | Behavioural rule, can be skipped; no second audit yet on how often it fires |
| 2 | Put the lesson in the tool description | One-line `LESSON:` prefix; full context stays in the wiki page; same idea as docs-as-docstrings (@tonydzi) | Only for tools you control; costs tokens every session |

## Extensions and tools
- giodra96: "Project Wiki", an extension of the pattern for software codebases (https://github.com/giodra96/project-wiki).
- learnopengles: "LLM Wiki: Mindmap Extension", pasted into the LLM after the pattern; an "interactive map" of values, lessons, cares and what one hopes to pass on. Inspired by a Jen Zhu tweet (the "tractable form of brain upload" per Karpathy) and "digital gardens".
- equationalapplications: Jev and OpenJev (https://huggingface.co/openjev/openjev) as a faster, cheaper classifier than LLMs for facts and relationships, auto-classifying the wiki into a knowledge graph with a fixed schema (ontology) of node and edge types. OpenJev "is not an LLM".
- Roylin1003: thanks to Karpathy; links https://roynexus.com/ and a Substack post "How to build a knowledge twin".

## Trustworthy compiled memory (XBlueSky, Sep 22)
Follow-up after dogfooding Cortexes on real Claude Code sessions: "the hard part of an LLM wiki is not retrieval — it is making the compiled memory trustworthy."
- **Fail open.** A transcript-filter payload drift silently produced unusable records for two weeks. Every filtering stage was optional, yet one exception could discard the whole session. Now the recorder degrades per stage, preserves raw content on failure, logs redacted diagnostics, and moves a temp file into the vault only after rendering succeeds.
- **Provenance and identity.** SessionEnd can fire repeatedly on a growing transcript, so strict-prefix snapshots are reclaimed, but only within the same repo; a cross-repo prefix pair would have erased a repo's only record for months. A whitespace difference around a distillation marker changed source hashes, making distilled records look modified. Fix validated against 1,174 real Raws and their pre-marker git blobs.
- **Ranking vs score vs provenance.** Cortexes uses BM25 + vector search with RRF. A BM25-only hit could rank #1 with `score: 0.0`, read by the agent as low confidence. Fixing the prompt wasn't enough: hybrid-only hits now get cosine backfilled, and repo/type/category filters are applied consistently by vector, BM25 and graph streams.
- Conclusion: "automatic capture is easy. The real system is everything that prevents silent loss, duplicate memory, stale state, misleading confidence, and accidental over-retrieval." Repo: https://github.com/XBlueSky/cortexes

## Capture layer via Telegram (mohitagw15856, Sep 22)
- Telegram bot takes plain-language messages ("ate paneer bhurji and 2 rotis", "spent 12 on lunch at Pret", "remind me at 6pm to call mum"); Claude classifies each with structured outputs and writes into fixed-header markdown tables in the Obsidian vault (`life/` for food, habits, money, words, reminders, people).
- Claude Code remains the wiki maintainer per the gist: /ingest, /query, /lint, with CLAUDE.md as the contract. Same three layers plus `inbox/` and `life/` in front.
- Lessons: fixed table headers let the bot, Obsidian Dataview and Claude Code trust the same file; one small typed call per capture (intent first, then the specific parser) beats prose prompting; let the bot finish structured captures itself and keep the IDE session for synthesis; timestamp by send time, not processing time; a self-editing pinned "Today" message mattered most.
- Template: https://github.com/mohitagw15856/second-brain-template

## Benchmark question (oefi, Sep 23)
oefi: "So did anyone ran a host of benchmarks to verify the claims 'Why this works'?" plantdaddy99 replied by email: "Ifthey didnt they should, why dont you". The rest of that comment is quoted email headers and footer boilerplate.

**Covers:** Gist comments dated Sep 21–23, 2026 (kaimys through plantdaddy99); the chunk contains repeated GitHub "Uh oh! There was an error while loading" placeholders, and learnopengles' comment is partly garbled.
