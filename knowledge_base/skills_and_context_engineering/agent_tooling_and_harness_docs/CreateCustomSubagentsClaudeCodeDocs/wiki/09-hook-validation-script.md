> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Hook Validation Script (Read-Only SQL Guard) and Next Steps

**In one sentence:** A small bash hook script reads the Bash command from stdin JSON, blocks SQL write keywords with exit code 2, and so acts as a backstop behind the subagent's system prompt, after which the docs point to plugins, the Agent SDK and MCP servers as next steps.

## Key points
- The script `validate-readonly-query.sh` blocks SQL write operations and allows SELECT queries.
- It reads the hook's JSON input from stdin (`INPUT=$(cat)`) and extracts the command with `jq -r '.tool_input.command // empty'`.
- If the command is empty, the script exits 0 and allows it.
- It blocks case-insensitively, using `grep -iE` with word boundaries, on these keywords: INSERT, UPDATE, DELETE, DROP, CREATE, ALTER, TRUNCATE, REPLACE, MERGE.
- On a match it prints "Blocked: Write operations not allowed. Use SELECT queries only." to stderr and exits with code 2. Otherwise it exits 0.
- Exit code 2 blocks the operation and feeds the error message back to Claude.
- The system prompt already tells the subagent to refuse write requests, so the hook is a backstop: if the subagent tries a write anyway, Claude Code blocks it and the subagent sees the "Blocked" message.
- On macOS and Linux the script must be executable (`chmod +x ./scripts/validate-readonly-query.sh`). On Windows, write it in PowerShell and add `shell: powershell` to the hook entry.

---

## The script

```bash
#!/bin/bash
# Blocks SQL write operations, allows SELECT queries

# Read JSON input from stdin
INPUT=$(cat)

# Extract the command field from tool_input using jq
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')

if [ -z "$COMMAND" ]; then
  exit 0
fi

# Block write operations (case-insensitive)
if echo "$COMMAND" | grep -iE '\b(INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|TRUNCATE|REPLACE|MERGE)\b' > /dev/null; then
  echo "Blocked: Write operations not allowed. Use SELECT queries only." >&2
  exit 2
fi

exit 0
```

(The source text shows the script flattened onto one line; line breaks are restored here.)

## Making it executable

| Platform | What to do |
|---|---|
| macOS and Linux | `chmod +x ./scripts/validate-readonly-query.sh` |
| Windows | Write the validation script in PowerShell and add `shell: powershell` to the hook entry. See "running hooks in PowerShell". |

## How the hook behaves

- The hook receives JSON via stdin, with the Bash command in `tool_input.command`.
- Exit code 2 blocks the operation and feeds the error message back to Claude.
- The docs refer to Hooks for details on exit codes and to Hook input for the complete input schema.
- Defense in depth: the system prompt tells the subagent to refuse write requests, and the hook is a backstop. If the subagent attempts a write anyway, Claude Code blocks the command and the subagent sees the message `Blocked: Write operations not allowed. Use SELECT queries only.`

## Next steps

Related features to explore after understanding subagents:
- **Distribute subagents with plugins** to share subagents across teams or projects.
- **Run Claude Code programmatically with the Agent SDK** for CI/CD and automation.
- **Use MCP servers** to give subagents access to external tools and data.

**Covers:** the tail of the "Create custom subagents" page: the end of the conditional-rules hook example (validation script, executable setup, hook behavior) and the "Next steps" section.
