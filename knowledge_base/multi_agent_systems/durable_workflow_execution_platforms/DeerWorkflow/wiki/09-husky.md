> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .husky
**In one sentence:** The `.husky` component is a single `pre-commit` git hook that enforces local quality gates by running staged-file linting followed by a typecheck.
## Key points
- The `.husky` component consists of exactly one source file, `.husky/pre-commit` (.husky/pre-commit:1).
- The hook's first command runs staged-file checks via `bunx lint-staged` (.husky/pre-commit:1).
- The hook's second command runs the repository typecheck via `bun run typecheck` (.husky/pre-commit:2).
- The two commands run in fixed order: `bunx lint-staged` precedes `bun run typecheck` (.husky/pre-commit:1, .husky/pre-commit:2).
- No other hooks, scripts, or configuration files are present in this component beyond `.husky/pre-commit` (.husky/pre-commit:1).
---
## .husky/pre-commit
Verbatim hook body (2 commands):
```sh
bunx lint-staged
bun run typecheck
```

| Line | Command | Purpose as named |
|---|---|---|
| .husky/pre-commit:1 | `bunx lint-staged` | Run lint-staged on staged files |
| .husky/pre-commit:2 | `bun run typecheck` | Run the repo `typecheck` script |

No files were noted as truncated in the chunk; the component's full recorded content is the two commands above.
**Covers:** `.husky/pre-commit`
