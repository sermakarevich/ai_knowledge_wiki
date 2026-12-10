> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude/` directory provides in-repo agent scaffolding — a test agent definition, slash-command prompts, permission/hook settings, and a verify skill — that configures how Claude assists with commits, changelogs, issue triage, and build-script verification.
## Key points
- `.claude/agents/test-agent.md:1-3` defines a `test-agent` with `description: A simple test agent for SDK testing` and `tools: Read`, whose body instructs it to provide brief, helpful answers.
- `.claude/commands/commit.md:1-3` defines a `Create a git commit` command restricted to `allowed-tools: Bash(git add:*), Bash(git status:*), Bash(git commit:*)` and requires staging plus committing in a single message with no other text.
- `.claude/commands/generate-changelog.md:1-3` defines a changelog command with `allowed-tools: Edit, Bash(git add:*), Bash(git commit:*)` that adds a new version section after the `# Changelog` heading and commits it as `docs: update changelog for v{new_version}`.
- `.claude/commands/label-issue.md:1-3` defines an issue-triage assistant restricted to `Bash(./scripts/gh.sh:*)` and `Bash(./scripts/edit-issue-labels.sh:*)` whose only action is applying labels via `./scripts/edit-issue-labels.sh`, never posting comments.
- `.claude/settings.json:1-10` allows four Bash commands (`ruff check`, `ruff format`, two `pytest` forms) and sets `"deny": []`, so no permission is explicitly denied.
- `.claude/settings.json:11-23` registers a `PostToolUse` hook with `matcher: Edit|Write|MultiEdit` that runs `python -m ruff check src/ tests/ scripts/ --fix && python -m ruff format src/ tests/ scripts/`.
- `.claude/skills/verify/SKILL.md:1-3` defines a `verify` skill for driving `scripts/download_cli.py`, `scripts/build_wheel.py`, `scripts/update_cli_version.py`, and `scripts/_cli_version_validation.py` end-to-end without touching the network.
- No files in this chunk were noted as truncated; all six source files are shown in full.
---
## Agents
Single test agent used for SDK testing.

`.claude/agents/test-agent.md` (full, 10 lines):
```markdown
---
name: test-agent
description: A simple test agent for SDK testing
tools: Read
---

# Test Agent

You are a simple test agent. When asked a question, provide a brief, helpful answer.
```

| Field | Value |
|---|---|
| `name` | `test-agent` |
| `description` | `A simple test agent for SDK testing` |
| `tools` | `Read` |

## Commands
Three slash-command prompts, each with `allowed-tools` frontmatter and a task body.

| Command file | `description` | `allowed-tools` |
|---|---|---|
| `.claude/commands/commit.md` | `Create a git commit` | `Bash(git add:*)`, `Bash(git status:*)`, `Bash(git commit:*)` |
| `.claude/commands/generate-changelog.md` | `Generate changelog for a new release version` | `Edit`, `Bash(git add:*)`, `Bash(git commit:*)` |
| `.claude/commands/label-issue.md` | `Apply labels to GitHub issues` | `Bash(./scripts/gh.sh:*)`, `Bash(./scripts/edit-issue-labels.sh:*)` |

### commit
`.claude/commands/commit.md:5-10` injects context via backtick commands:
```markdown
## Context

- Current git status: !`git status`
- Current git diff (staged and unstaged changes): !`git diff HEAD`
- Current branch: !`git branch --show-current`
- Recent commits: !`git log --oneline -10`
```
`.claude/commands/commit.md:12-14` task constraint (verbatim):
```markdown
Based on the above changes, create a single git commit.

You have the capability to call multiple tools in a single response. Stage and create the commit using a single message. Do not use any other tools or do anything else. Do not send any other text or messages besides these tool calls.
```

### generate-changelog
`.claude/commands/generate-changelog.md:6-15` task body (verbatim):
```markdown
You are updating the changelog for the new release.

Update CHANGELOG.md to add a new section for the new version at the top of the file, right after the '# Changelog' heading.

Review the recent commits and merged pull requests since the last release to generate meaningful changelog content for the new version. Follow the existing format in CHANGELOG.md with sections like:
- Breaking Changes (if any)
- New Features
- Bug Fixes
- Documentation
- Internal/Other changes

Include only the sections that are relevant based on the actual changes. Write clear, user-focused descriptions.

After updating CHANGELOG.md, commit the changes with the message "docs: update changelog for v{new_version}".
```

### label-issue
Triage flow defined in `.claude/commands/label-issue.md:14-34` (verbatim excerpts):
```markdown
Issue Information:

- REPO: ${{ github.repository }}
- ISSUE_NUMBER: ${{ github.event.issue.number }}

TASK OVERVIEW:

1. First, fetch the list of labels available in this repository by running: `./scripts/gh.sh label list`. Run exactly this command with nothing else.

2. Next, use gh wrapper commands to get context about the issue:

   - Use `./scripts/gh.sh issue view ${{ github.event.issue.number }}` to retrieve the current issue's details
   - Use `./scripts/gh.sh search issues` to find similar issues that might provide context for proper categorization
```
`.claude/commands/label-issue.md:43-51` selection and application rules (verbatim):
```markdown
5. Apply the selected labels:
   - Use `./scripts/edit-issue-labels.sh --add-label LABEL1 --add-label LABEL2` to apply your selected labels (issue number is read from the workflow event)
   - DO NOT post any comments explaining your decision
   - DO NOT communicate directly with users
   - If no labels are clearly applicable, do not apply any labels
```
`.claude/commands/label-issue.md:8-10` and `:53-60` guardrails: `Don't post any comments or messages to the issue`, must add a priority label (`P1`, `P2`, or `P3`), consider `android`/`ios` platform labels, and use `duplicate` only for another OPEN issue.

## Settings
`.claude/settings.json` (full, 25 lines):
```json
{
  "permissions": {
    "allow": [
      "Bash(python -m ruff check src/ tests/ scripts/ --fix)",
      "Bash(python -m ruff format src/ tests/ scripts/)",
      "Bash(python -m mypy src/ scripts/)",
      "Bash(python -m pytest tests/)",
      "Bash(python -m pytest tests/*)"
    ],
    "deny": []
  },
  "hooks": {
    "PostToolUse": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python -m ruff check src/ tests/ scripts/ --fix && python -m ruff format src/ tests/ scripts/"
          }
        ],
        "matcher": "Edit|Write|MultiEdit"
      }
    ]
  }
}
```

| Section | Key | Value |
|---|---|---|
| `permissions.allow` | 5 entries | `Bash(python -m ruff check src/ tests/ scripts/ --fix)`, `Bash(python -m ruff format src/ tests/ scripts/)`, `Bash(python -m mypy src/ scripts/)`, `Bash(python -m pytest tests/)`, `Bash(python -m pytest tests/*)` |
| `permissions.deny` | empty | `[]` |
| `hooks.PostToolUse[0].matcher` | tool matcher | `Edit\|Write\|MultiEdit` |
| `hooks.PostToolUse[0].hooks[0].type` | hook type | `command` |
| `hooks.PostToolUse[0].hooks[0].command` | command | `python -m ruff check src/ tests/ scripts/ --fix && python -m ruff format src/ tests/ scripts/` |

## Skills — verify
`.claude/skills/verify/SKILL.md:1-3` frontmatter (verbatim):
```markdown
---
name: verify
description: Drive this repo's build/release scripts end-to-end without touching the network. Use when verifying changes to scripts/download_cli.py, scripts/build_wheel.py, scripts/update_cli_version.py, or scripts/_cli_version_validation.py.
---
```
Core rules:
- `.claude/skills/verify/SKILL.md:6-8`: the SDK itself is driven through `import claude_agent_sdk`, but `scripts/` are CLIs run by release workflows and must be verified by running them, not importing them.
- `.claude/skills/verify/SKILL.md:10-14`: NEVER run the real installer — `scripts/download_cli.py` shells out to `curl https://claude.ai/install.sh | bash`, which overwrites the developer's `claude` binary; do not run `bash install.sh` or invoke `download_cli.py` with `latest`/`stable` against the real network.
- `.claude/skills/verify/SKILL.md:18-20`: instead use stub `curl`/`bash`/`powershell` on a temp `PATH` under `env -i` with an isolated `HOME` so `find_installed_cli()` cannot discover the real binary.

Harness (`.claude/skills/verify/SKILL.md:23-45`, verbatim):
```bash
SB=$(mktemp -d); mkdir -p $SB/stub $SB/home $SB/repo/src/claude_agent_sdk
cp scripts/{download_cli.py,build_wheel.py,update_cli_version.py,_cli_version_validation.py} $SB/repo/scripts/
printf '__cli_version__ = "2.1.208"\n' > $SB/repo/src/claude_agent_sdk/_cli_version.py

cat > $SB/stub/curl <<'EOF'
#!/bin/bash
out=""; prev=""; for a in "$@"; do [ "$prev" = "-o" ] && out="$a"; prev="$a"; done
echo "[stub curl] argv: $*" >> "$MARKER"
[ -n "$out" ] && printf '%b' "${CURL_BODY:-#!/bin/bash\necho hi\n}" > "$out"
exit ${CURL_EXIT:-0}
EOF
cat > $SB/stub/bash <<'EOF'
#!/bin/bash
{ echo "[stub bash] argc=$#"; for a in "$@"; do echo "    <$a>"; done; } >> "$MARKER"
EOF
chmod +x $SB/stub/*

cd $SB/repo
env -i HOME=$SB/home PATH=$SB/stub:/usr/bin:/bin MARKER=$SB/m \
    CLAUDE_CLI_VERSION=2.1.208 .venv/bin/python scripts/download_cli.py
```
`.claude/skills/verify/SKILL.md:47-48` notes `run_command()` captures the child output, so stubs must log to a `$MARKER` file since stderr is swallowed.

Flows worth driving (`.claude/skills/verify/SKILL.md:52-64`):
- `update_cli_version.py <version>`: concrete version writes the file; `latest`/`stable`, `v2.1.207`, `next`, `2.1`, and quote-breakout strings each exit 1 with distinct messages, leaving the file untouched.
- `build_wheel.py --skip-sdist`: reads the pin then chains into `download_cli.py`; rewriting `_cli_version.py` to a moving tag / single quotes / garbage / deleting it must fail before any subprocess spawns; `--cli-version <v>` bypasses the pin.
- `download_cli.py`: `CURL_BODY` as HTML error page or empty proves body check refuses with no retry; empty `PATH` proves missing `curl` fails fast in one attempt; `CURL_EXIT=22` proves transient failure retries 3x.
- Windows path behind `platform.system() == "Windows"` is driven by patching `m.platform.system` to `Windows` with a stub `powershell` honouring `$env:CLAUDE_CLI_INSTALL_SCRIPT`.

Gotchas (`.claude/skills/verify/SKILL.md:72-76`): `${CURL_BODY:-default}` treats empty body as unset (use a `: > "$out"` stub for the empty-body branch); retry path sleeps with jitter up to 5s then 2s + 4s, so a full three-attempt run takes ~10s.

**Covers:** `.claude/agents/test-agent.md`, `.claude/commands/commit.md`, `.claude/commands/generate-changelog.md`, `.claude/commands/label-issue.md`, `.claude/settings.json`, `.claude/skills/verify/SKILL.md`
