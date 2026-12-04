> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Continuing Conversations

**In one sentence:** Successive `claude -p` calls can share one conversation, either by using `--continue` for the most recent session or by capturing a session ID and passing it to `--resume` for a specific one.

## Key points
- `claude -p "..." --continue` continues the most recent conversation, so a follow-up request such as "Now focus on the database queries" builds on the earlier review.
- `--continue` can be chained: the docs show three calls in a row (initial review, database focus, summary of all issues).
- When running multiple conversations, capture the session ID with `claude -p "..." --output-format json | jq -r '.session_id'` and pass it to `--resume`.
- `--resume` finds the session by ID in any project on this machine, so the two commands can run from different directories.
- Before v2.1.223, Claude Code looked for the ID only in the current project directory and its git worktrees, so both commands had to run from the same directory.
- Instead of a session ID, `--resume` accepts the absolute path to a session's `.jsonl` transcript file, and Claude Code continues the conversation stored in that file.
- Next steps pointed to by the docs: Agent SDK quickstart, CLI reference, GitHub Actions, GitLab CI/CD.

---

## Continue the most recent conversation

```bash
# First request
claude -p "Review this codebase for performance issues"

# Continue the most recent conversation
claude -p "Now focus on the database queries" --continue
claude -p "Generate a summary of all issues found" --continue
```

## Resume a specific conversation

> "If you're running multiple conversations, capture the session ID to resume a specific one:"

```bash
session_id=$(claude -p "Start a review" --output-format json | jq -r '.session_id')
claude -p "Continue that review" --resume "$session_id"
```

| Option | What it continues |
|---|---|
| `--continue` | The most recent conversation |
| `--resume <session_id>` | The session with that ID, found in any project on this machine |
| `--resume <absolute path to .jsonl>` | The conversation stored in that transcript file |

> "You can run the two commands from different directories: Claude Code finds the session by its ID in any project on this machine. Before v2.1.223, Claude Code looked for the ID only in the current project directory and its git worktrees, so you had to run both commands from the same directory."

## Next steps
- Agent SDK quickstart: build your first agent with Python or TypeScript
- CLI reference: all CLI flags and options
- GitHub Actions: use the Agent SDK in GitHub workflows
- GitLab CI/CD: use the Agent SDK in GitLab pipelines

**Covers:** The "continue conversations" section of the page (`--continue`, `--resume`, session ID capture) through the closing "Next steps" list.
