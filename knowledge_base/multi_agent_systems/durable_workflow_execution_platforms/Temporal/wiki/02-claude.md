> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .claude
**In one sentence:** The `.claude` component provides a `review` agent skill that scopes automated code review to read-only inspection tools and reuses the repository's Copilot instructions.
## Key points
- The component consists of a single skill file at `.claude/skills/review/SKILL.md` (`.claude/skills/review/SKILL.md:1`).
- It declares the skill name as `review` in frontmatter (`.claude/skills/review/SKILL.md:2`).
- It describes the skill as reviewing code for common issues, triggered when reviewing PRs, suggesting code changes, or when the user asks to review code (`.claude/skills/review/SKILL.md:3`).
- It restricts the skill to three allowed tools: `Read`, `Grep`, and `Glob` (`.claude/skills/review/SKILL.md:4`).
- It defines a `# Code Review Skill` heading as the skill body (`.claude/skills/review/SKILL.md:6`).
- It delegates review guidance by referencing `@.github/copilot-instructions.md` (`.claude/skills/review/SKILL.md:8`).
---
## Review skill
The only module in this component is the `review` skill definition (`.claude/skills/review/SKILL.md:1`).

Frontmatter configuration (`.claude/skills/review/SKILL.md:1-5`):

| Parameter | Value |
|---|---|
| `name` | `review` |
| `description` | `Review code for common issues. Use when reviewing PRs, suggesting code changes, or when user asks to review code.` |
| `allowed-tools` | `Read, Grep, Glob` |

Verbatim skill body (`.claude/skills/review/SKILL.md:6-8`):

```
# Code Review Skill

@.github/copilot-instructions.md
```

No truncated files were noted in the chunk; the single 10-line source file is fully shown.
**Covers:** `.claude/skills/review/SKILL.md`
