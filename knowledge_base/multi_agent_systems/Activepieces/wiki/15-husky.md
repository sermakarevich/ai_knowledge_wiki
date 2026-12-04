[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .husky
**In one sentence:** The `.husky` directory provides local git quality gates that lint commit messages, block `.env` files, and guard pushes to `main` with optional lint and test runs.
## Key points
- `commit-msg` hook delegates message validation to commitlint via `npx --no -- commitlint --edit ${1}` (`.husky/commit-msg:5`).
- Every hook bootstraps husky with `. "$(dirname -- "$0")/_/husky.sh"` before any custom logic (`.husky/commit-msg:2`, `.husky/pre-commit:2`, `.husky/pre-push:2`).
- `pre-commit` hook scans only staged files via `git diff --cached --name-only` filtered by `grep '\.env'` (`.husky/pre-commit:5`).
- `pre-commit` hook aborts the commit with `exit 1` and prints the offending paths plus an `git reset HEAD <file>` remediation hint when any `.env` match is staged (`.husky/pre-commit:6-9`).
- `pre-push` hook rejects any direct push whose `remote_ref` equals `refs/heads/main` by reading `local_ref local_sha remote_ref remote_sha` lines from stdin (`.husky/pre-push:8-14`).
- `pre-push` hook is a no-op when `SKIP_CHECK` is non-empty, auto-runs checks when `CLAUDE_PUSH=yes`, and defaults to skip in non-TTY or CI environments (`.husky/pre-push:4-6`, `.husky/pre-push:16-18`, `.husky/pre-push:28-30`).
- `pre-push` interactive mode prompts on `/dev/tty` for `Y`es / `n`o / `l`int-only and dispatches on `RUN_CHECKS` to full lint+tests, `lint-dev` auto-fix, or skip (`.husky/pre-push:20-27`, `.husky/pre-push:32-54`).
---
## commit-msg
Validates the commit-message file passed by git (`${1}`) with commitlint:

```sh
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"


npx --no -- commitlint --edit ${1}
```

Exact invocation (`.husky/commit-msg:5`): `npx --no -- commitlint --edit ${1}`, where `${1}` is the message-file parameter supplied by the `commit-msg` hook.

## pre-commit
Blocks accidental secret commits by rejecting staged `.env` files:

```sh
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"

# Prevent committing .env files
ENV_FILES=$(git diff --cached --name-only | grep '\.env' || true)
if [ -n "$ENV_FILES" ]; then
  echo "Error: Attempting to commit .env files:"
  echo "$ENV_FILES"
  echo "Please unstage them with: git reset HEAD <file>"
  exit 1
fi
```

Behavior (`.husky/pre-commit:4-9`): only `--cached` (staged) names are inspected; `|| true` keeps the hook from failing when `grep` finds nothing; a non-empty `$ENV_FILES` prints the list and exits non-zero.

## pre-push
Guards `main`, then optionally runs lint and tests before push:

```sh
#!/usr/bin/env sh
. "$(dirname -- "$0")/_/husky.sh"

if [ -n "${SKIP_CHECK:-}" ]; then
  exit 0
fi

while read -r local_ref local_sha remote_ref remote_sha
do
    if [ "$remote_ref" = "refs/heads/main" ]; then
        echo "Direct pushes to 'main' are not allowed. Please use a feature branch and a pull request."
        exit 1
    fi
done
```

Full mode (`*` branch of `case "$RUN_CHECKS"`, `.husky/pre-push:47-53`) runs, in order:

| Step | Command (`.husky/pre-push:48-51`) | On failure |
|---|---|---|
| Lint core | `npm run lint-core` | Prints `Lint failed...` plus `npm run lint-dev` and `npx turbo run lint --filter="<packageName>" --force -- --fix` hints, `exit 1` |
| Lint affected | `npm run lint-affected` | Same lint-failure message, `exit 1` |
| Unit tests | `npm run test-unit` | Prints `Unit tests failed...`, `exit 1` |
| API tests | `npm run test-api` | Prints `API tests failed...`, `exit 1` |

Selection logic (`.husky/pre-push:16-30`):

| Condition | `RUN_CHECKS` value |
|---|---|
| `SKIP_CHECK` non-empty (`.husky/pre-push:4-6`) | hook exits `0` immediately |
| `CLAUDE_PUSH=yes` (`.husky/pre-push:16-17`) | `RUN_CHECKS="y"` (full checks, no prompt) |
| `CI` set and not `false`/`0` (`.husky/pre-push:18-19`) | `RUN_CHECKS="n"` (skip) |
| stdout is a TTY, `[ -t 1 ]` (`.husky/pre-push:20-27`) | Prompt `Run checks before pushing? [Y]es (lint + tests) / [n]o / [l]int only` on `/dev/tty`, `read -r RUN_CHECKS < /dev/tty`, fallback to `n` on read failure |
| otherwise (`.husky/pre-push:28-30`) | `RUN_CHECKS="n"` (skip; covers IDE/CI git runs on a pipe) |

Dispatch (`case "$RUN_CHECKS"`, `.husky/pre-push:32-54`):

| Pattern | Action |
|---|---|
| `[nN][oO]\|[nN]` | `echo "Skipping lint and tests."` |
| `[lL][iI][nN][tT]\|[lL]` | `npm run lint-dev`; if `git status --porcelain` is non-empty, print `lint-dev auto-fixed files. Commit the changes before pushing:`, `git status --short`, `exit 1` |
| `*` (default/yes) | Full lint + tests sequence above |

No files were noted as truncated in this chunk; all three hooks are fully shown.

**Covers:** `.husky/commit-msg`, `.husky/pre-commit`, `.husky/pre-push`
