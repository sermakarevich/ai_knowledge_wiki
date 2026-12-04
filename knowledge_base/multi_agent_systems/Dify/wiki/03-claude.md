> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` component registers a single Claude Code `PreToolUse` hook that intercepts `Bash` tool calls with the command `npx -y block-no-verify@1.1.1`.
## Key points
- The component consists of exactly one source file, `.claude/settings.json` with 16 lines (`.claude/settings.json:1`).
- The file defines a top-level `hooks` object that holds all hook configuration (`.claude/settings.json:2`).
- It configures a single `PreToolUse` hook entry, so the guard runs before tool use (`.claude/settings.json:3`).
- The hook's `matcher` is `"Bash"`, so it applies only to Bash tool invocations (`.claude/settings.json:5`).
- The nested `hooks` array contains one hook action of `"type": "command"` (`.claude/settings.json:6-8`).
- That command action executes `npx -y block-no-verify@1.1.1`, blocking the matched invocation (`.claude/settings.json:9`).
---
## .claude/settings.json
Verbatim configuration excerpt (`.claude/settings.json:1-16`):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "npx -y block-no-verify@1.1.1"
          }
        ]
      }
    ]
  }
}
```

Exact parameter names used are `hooks` (`.claude/settings.json:2`), `PreToolUse` (`.claude/settings.json:3`), `matcher` (`.claude/settings.json:5`), `type` (`.claude/settings.json:8`), and `command` (`.claude/settings.json:9`).

| Key | Value | Location |
|---|---|---|
| `hooks` | object containing `PreToolUse` | `.claude/settings.json:2` |
| `PreToolUse` | array with one matcher entry | `.claude/settings.json:3` |
| `matcher` | `"Bash"` | `.claude/settings.json:5` |
| `type` | `"command"` | `.claude/settings.json:8` |
| `command` | `"npx -y block-no-verify@1.1.1"` | `.claude/settings.json:9` |

No truncated files were noted in the chunk; the single file is fully present.

**Covers:** `.claude/settings.json`
