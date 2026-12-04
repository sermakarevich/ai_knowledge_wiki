> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Obelyth Cortex v2.0.2: Quote Checking Against Git Commits

**In one sentence:** A comment on Karpathy's LLM-wiki gist presents Obelyth Cortex v2.0.2, an MCP server over a private Git repo of Markdown that checks, with no model involved, that every quote in an answer exists in the cited note at that commit, followed by a short thread asking how this differs from the IWE tool.

## Key points
- The stated hard part of an LLM-maintained wiki is trusting what it tells you later; Cortex adds a check with no model in it that confirms each quote is in the cited note at that commit.
- Cortex stores the wiki as Markdown in a private GitHub repo: every note write is a commit, INDEX.md rebuilds, and captures land in a daily log.
- Queries work as `brain_ask` answers followed by quote checking; quotes from retracted passages come back SUPERSEDED.
- Lint flags stale stamps, superseded links and secret-shaped text; guests can only ask and propose, and nothing they send is committed until the owner accepts it.
- A known past bug: a note could forge a file boundary and earn VERIFIED for a fabricated answer; the fix is that the reader now cites an opaque per-commit tag, never a path (`lib/ask.ts`).
- Write path is "refuse rather than repair": an oversized capture is refused, never truncated, and a capture returns its commit SHA; the model is told never to claim a save without one.
- Passing tests grew from 439 at v1.0.0 (Aug 11) to 3,068 at v2.0.2 (Oct 1); 139 database tests run separately against real Postgres and Valkey, and a single skip fails the release.
- Releases are attested tarballs, self-hosted under AGPL-3.0, starting blank; a commenter notes IWE can implement the same pattern but structural checks do not verify factual accuracy.

---

## The gist: Obelyth Cortex v2.0.2
Mapped onto the pattern's operations:

| Part | What Cortex does |
|---|---|
| Wiki, index, log | Markdown in a private GitHub repo. Every note write is a commit; INDEX.md rebuilds; captures land in a daily log. |
| Ingest | Edit in place, append to the log, or import a folder. "No raw-source compiler yet." |
| Query | `brain_ask` answers, then the quote is checked. Quotes from retracted passages come back SUPERSEDED. |
| Lint | Flags stale stamps, superseded links, secret-shaped text. |
| Schema | One MCP server for every client; setup wires Claude Code, Cursor, Gemini CLI, claude.ai and ChatGPT. |
| Trust | Guests can only ask and propose. Nothing they send is committed until you accept it. |

Self-hosted, AGPL-3.0, starts blank. The author invites readers to import a copy of their notes and report where a stamp is wrong. Links: Repo, v2.0.2 release, Roadmap.

## A bug the authors admit
"One we got wrong: a note could once forge a file boundary and earn VERIFIED for a fabricated answer. The reader now cites an opaque per-commit tag, never a path (lib/ask.ts)."

## Write path (reply to @crajah)
- "we refuse rather than repair where we can."
- An oversized capture is refused, never truncated.
- A capture returns its commit SHA, and the model is told never to claim a save without one.
- "Trusted writes don't pass extraction gates like yours yet."

## Check it yourself
- Passing tests: 439 at v1.0.0 (Aug 11) → 3,068 at v2.0.2 (Oct 1).
- The 139 database tests run separately against real Postgres and Valkey; a single skip fails the release.
- Each release re-runs its checks at the tag, waits for a maintainer, and ships an attested tarball.

```
gh release download v2.0.2 -R Obelyth/cortex -p '*.tar.gz'
gh attestation verify cortex-v2.0.2.tar.gz -R Obelyth/cortex
```

## Comment thread: how is this different from IWE?
- **gimalay (Oct 4, 2026):** "How does this differ from teaching your agent to use iwe-org/iwe?" and links their own gist on using the pattern with iwe.
- **alfabarisl18-ops (Oct 5, 2026):** Yes, if you teach the agent the same workflow, IWE can implement the pattern. Karpathy's gist gives the methodology: preserve raw sources, incrementally maintain a derived wiki, and use ingest/query/lint instead of repeatedly synthesizing from raw documents. IWE supplies concrete tools for the Markdown graph, but connecting it alone doesn't specify that workflow. The linked example keeps the three layers and operations, adding inclusion-link navigation, deterministic schema/orphan checks, and renames that update references. Those checks validate structure; contradictions, stale claims, and factual accuracy still need review.

**Covers:** the whole chunk: the Obelyth Cortex v2.0.2 gist comment and the two follow-up comments (Oct 4–5, 2026).
