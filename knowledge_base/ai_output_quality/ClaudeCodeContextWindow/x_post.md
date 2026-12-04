> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Explore the context window - Claude Code Docs — X post

## Post

Some Claude Code rules vanish in a long session.

When the context window fills, the history is summarized. Root CLAUDE.md is re-read from disk. Rules with `paths:` and nested CLAUDE.md files are summarized away.

Which of your rules would not survive?

## Long version

Some Claude Code rules disappear in a long session.

When the context window nears full, Claude Code compacts it: the history is summarized so the session can go on. What survives depends on where the rule lives.

- Root CLAUDE.md, unscoped rules, auto memory: re-read from disk
- Rules with `paths:` and nested CLAUDE.md files: loaded into the chat when a file triggers them, so they get summarized away
- Skills: re-injected, but capped at 5,000 tokens each and 25,000 total, and the start of the file is kept

Anthropic's page gives no data on how much a summary loses. Still, I'm moving must-keep rules to root CLAUDE.md.

Which of your rules would not survive?

## Reply

Source: Claude Code Docs (Anthropic), 2026. https://code.claude.com/docs/en/context-window

## Media

none

## Why this angle

Hook and take rest on the digest: "path-scoped rules and nested CLAUDE.md files enter message history when their trigger file is read, so compaction summarizes them away." It is the most actionable, least guessable detail in the page. The 5,000 and 25,000 skill caps are the supporting fact; I left out the file re-read limit, the thinking setting and the slash commands. The long version adds the page's gap (no data on summary loss) from critical_thinking.md.
