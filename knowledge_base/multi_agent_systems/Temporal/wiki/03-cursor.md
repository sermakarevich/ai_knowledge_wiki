[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .cursor
**In one sentence:** The `.cursor` component provides a single Cursor editor rule that applies code-review guidelines to Go files by delegating to the repo's Copilot instructions.
## Key points
- The component consists of exactly 1 source file, `.cursor/rules/review.mdc` (`.cursor/rules/review.mdc:1`).
- The rule file carries the description `Code review guidelines - apply when reviewing code or suggesting changes` (`.cursor/rules/review.mdc:2`).
- The rule targets Go sources via the glob pattern `**/*.go` (`.cursor/rules/review.mdc:3`).
- The rule is opt-in rather than default-on, with `alwaysApply: false` (`.cursor/rules/review.mdc:4`).
- The rule body is headed `# Code Review Guidelines` (`.cursor/rules/review.mdc:7`).
- The rule body delegates its content with the reference `@.github/copilot-instructions.md` (`.cursor/rules/review.mdc:9`).
---
## rules/review.mdc

Verbatim content of the only file in this component (`.cursor/rules/review.mdc:1-10`):

```
---
description: Code review guidelines - apply when reviewing code or suggesting changes
globs: "**/*.go"
alwaysApply: false
---

# Code Review Guidelines

@.github/copilot-instructions.md
```

| Config / flag | Exact value |
|---|---|
| `description` | `Code review guidelines - apply when reviewing code or suggesting changes` (`.cursor/rules/review.mdc:2`) |
| `globs` | `**/*.go` (`.cursor/rules/review.mdc:3`) |
| `alwaysApply` | `false` (`.cursor/rules/review.mdc:4`) |
| Body heading | `# Code Review Guidelines` (`.cursor/rules/review.mdc:7`) |
| Body reference | `@.github/copilot-instructions.md` (`.cursor/rules/review.mdc:9`) |

**Covers:** `.cursor/rules/review.mdc`
