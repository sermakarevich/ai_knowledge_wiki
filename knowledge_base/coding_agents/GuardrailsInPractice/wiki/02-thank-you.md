[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# One-repo trial (closing slide)
**In one sentence:** Try the guardrails on one repo this week by adding AGENTS.md, build checks, and git hooks, then bring questions to discussion.
## Key points
- The chunk proposes a one-repo, one-week trial rather than a wider rollout.
- Step one of the trial is to drop an `AGENTS.md` file at the repository root.
- Step two is to add Checkstyle to `mvn verify`.
- Step three is to add SpotBugs to `mvn verify`.
- Step four is to add one ArchUnit rule to `mvn verify`.
- Step five is to wire `.githooks/` through the project's Makefile.
- Questions and discussion are explicitly welcomed as the closing invitation.
- The slide lists references: agents.md, ArchUnit docs, and the project's Makefile and `.githooks/`.
---
## Try it on one repo this week
**Covers:** Closing thank-you slide

The slide's call to action is, verbatim:

> Try it on one repo this week:
> Drop an AGENTS.md at the root
> Add Checkstyle + SpotBugs + one ArchUnit rule to mvn verify
> Wire .githooks/ through your Makefile

| Action | Detail from chunk |
|---|---|
| Scope | One repo, this week |
| Context file | Drop an `AGENTS.md` at the root |
| Build checks | Checkstyle + SpotBugs + one ArchUnit rule added to `mvn verify` |
| Hooks | Wire `.githooks/` through your Makefile |

## Questions and references
**Covers:** Closing thank-you slide

- Closing line, verbatim: "Questions & discussion welcome."
- References line, verbatim: "📎 References: agents.md · ArchUnit docs · the project’s Makefile & .githooks/"
