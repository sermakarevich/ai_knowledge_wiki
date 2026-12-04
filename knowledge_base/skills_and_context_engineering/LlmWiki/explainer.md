> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# llm-wiki · GitHub — In Plain Language

## What is this about?

Andrej Karpathy published a short "idea file" on GitHub (a gist) describing a different way to let an AI work with your documents. Today, most tools work like this: you upload files, ask a question, and the AI searches for relevant pieces and answers. This is called RAG. The AI starts from zero on every question. Nothing it learned last time is kept.

Karpathy's idea is to have the AI build a **wiki** instead: a folder of ordinary text pages (markdown files) that link to each other. When you add a new article, the AI reads it and updates the pages it affects. One source can touch 10–15 pages. When you ask a good question, the answer can be saved as a new page. Over time, the wiki grows into a well-organised, cross-linked body of knowledge.

The gist is deliberately abstract. It describes the pattern, not a finished product. The comments underneath it (the bulk of the material here) are people trying the idea and reporting what happened. Three themes come up again and again:

- new tools and agents that apply the pattern,
- worries about whether you can trust what the wiki says,
- the cost of feeding all this text to the AI (a tool called sqz).

## Why does it matter?

Think about why people stop keeping notes. Reading and thinking are fun. The boring part is **bookkeeping**: updating summaries, fixing links, noticing that two pages disagree. That work grows faster than the benefit, so humans give up.

AI does not get bored. It does not forget a link, and it can edit 15 files in one pass. So the wiki's upkeep becomes almost free. The human is left with the interesting jobs: choosing sources, asking good questions, and deciding what it all means.

Karpathy's picture: "Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase."

The pattern also echoes an old idea, Vannevar Bush's Memex from 1945: a private store of documents joined by trails of association. Bush could not solve who would do the maintenance. An AI can.

One honest note: someone in the comments asked whether anyone had measured the claims in "Why this works". Nobody answered with numbers. The argument is reasonable, but it is mostly an argument, not a benchmark result.

## How does it work?

**Three layers**

1. **Raw sources.** Your articles, papers, and transcripts. The AI never edits these.
2. **The wiki.** Markdown pages owned and written by the AI.
3. **The schema.** A rules file (such as CLAUDE.md or AGENTS.md) that tells the AI how to behave like a careful librarian.

**Three operations**

- **Ingest:** read a new source and update all the pages it touches.
- **Query:** answer a question from the wiki, then file good answers back as new pages.
- **Lint:** a health check for contradictions, stale claims, orphan pages, and missing pages.

**Two special files**

- `index.md` is a catalogue the AI reads first when you ask something. Reportedly this works for around 100 sources and hundreds of pages without any fancy search.
- `log.md` is an append-only diary of what happened and when.

The whole thing is a git repository, so you get history, branches, and collaboration for free. An optional tool, qmd, adds local search when the wiki gets big.

**What the community added**

- **Fix contradictions when writing, not later.** One commenter declares up front which facts cannot both be true (for example "generates cash" vs "consumes cash"). Newer documents win, and old facts are closed off, never deleted. They report 94.0% on the LongMemEval memory test against 71.2% for Zep.
- **Make sure the AI actually looks.** Another found that the agent often did not open the wiki mid-task, and re-solved a problem the wiki already described. Their fix is a rule in the schema, plus a one-line "LESSON:" note in the tool description.
- **Fail loudly.** Capture pipelines should not silently produce junk. One pipeline produced unusable records for two weeks unnoticed.
- **sqz** shrinks tool output (build logs, test runs, repeated file reads) before it reaches the AI. Across 3,003 real compressions it saved 24.7% of tokens on average. Source code, stack traces, and secrets are left alone, and anything shrunk can be restored exactly. It is a deterministic tool with no AI inside.
- **Obelyth Cortex** checks, with no AI involved, that every quote in an answer really exists in the cited note at that exact git commit.

## Where can this be used?

- **Project knowledge.** One commenter built a mobile app with a wiki fed by tickets, meeting transcripts, decision records, and release notes. They said "the more we added, the more useful the wiki became."
- **Personal capture.** A Telegram bot that files quick notes into the wiki, using a fixed table format.
- **Codebases.** Wikis or graphs about a software project, so the AI remembers how the code fits together.
- **Research reading.** Feed in papers and articles over weeks, and let cross-references and contradictions pile up in one place.
- **Long-running coding agents.** Compress tool output with sqz, and let the agent search past output instead of re-running commands.
- **Anywhere trust matters.** Quote checking suits notes that will later be quoted back to you as fact.

Some tools already plug in: OpenCode, Claude Code, Cursor, Gemini CLI, and others, often through MCP servers (a standard way for AI tools to call outside programs).

## Conclusions & takeaways

- The big idea is to **compile knowledge once and keep it current**, instead of rediscovering it on every question.
- It works because the AI takes over the boring maintenance. The human keeps judgment.
- The hard part is not search. It is **getting the agent to consult the wiki** and **trusting what it wrote**.
- Good habits from the comments: decide conflicts at write time, keep old facts instead of deleting them, refuse bad writes instead of patching them, and check quotes against the source.
- Saving tokens is not the same as saving money. With prompt caching, repeated text is already cheap, and over-compressing can cost extra turns.
- Be careful with the numbers. They come from individual commenters on a gist, not from independent studies. The sqz author even admits that exact repeated file reads are rare (1 of 542 in one count).
- The pattern is easy to try: a folder of markdown, a rules file, and an AI agent.

## Jargon decoder

| Term | Plain meaning |
|---|---|
| RAG | Retrieval-augmented generation. The AI searches your documents for pieces to read before answering each question. |
| LLM | Large language model, the kind of AI behind Claude or ChatGPT. |
| Wiki | A folder of linked pages. Here, written and maintained by the AI. |
| Markdown | Simple text format with light marks for headings and links. Easy for people and AI to read. |
| Schema (CLAUDE.md / AGENTS.md) | A rules file that tells the AI how to run the wiki. |
| Ingest / Query / Lint | Add a source / ask a question / run a health check for errors and stale facts. |
| MCP server | A small program that lets an AI tool use outside data or tools through a common standard. |
| Context window | The amount of text an AI can hold in mind at once. Everything in it costs tokens. |
| Token | A small chunk of text the AI reads and bills by, roughly three-quarters of a word. |
| Prompt caching | A discount when the provider has already seen the same text earlier in the conversation. |
| Deterministic | The same input always gives the same output, with no AI guessing. |
| Provenance | Where a fact came from, so you can check it. |
