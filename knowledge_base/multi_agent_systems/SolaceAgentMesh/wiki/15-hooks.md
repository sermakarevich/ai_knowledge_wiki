> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .hooks
**In one sentence:** The `.hooks` component is a conditional git pre-commit guard that runs the frontend `precommit` checks only when staged files touch `client/webui/frontend/`.
## Key points
- The component consists of a single 26-line shell script at `.hooks/pre-commit` (`.hooks/pre-commit:1-34` in chunk listing, script body `.hooks/pre-commit:9-33`).
- It detects staged frontend changes with `git diff --cached --name-only | grep "^client/webui/frontend/"` and stores the result in `FRONTEND_CHANGES` (`.hooks/pre-commit:12`).
- It skips all frontend work when `FRONTEND_CHANGES` is empty, exiting `0` immediately so non-frontend commits are unaffected (`.hooks/pre-commit:15-30`, `.hooks/pre-commit:33`).
- When frontend changes are detected, it prints `Frontend changes detected, running frontend pre-commit hook...` before delegating (`.hooks/pre-commit:15-16`).
- It resolves the repo root with `git rev-parse --show-toplevel` and changes into `client/webui/frontend`, exiting `1` if that `cd` fails (`.hooks/pre-commit:19`).
- It delegates the actual checks to `npm run precommit` executed from the frontend directory (`.hooks/pre-commit:22`).
- It propagates failure by capturing `$?` into `EXIT_CODE`, echoing `Frontend pre-commit hook failed`, and exiting with that code on non-zero status (`.hooks/pre-commit:25-29`).
---
## .hooks/pre-commit
Conditional frontend pre-commit dispatcher (`.hooks/pre-commit:9-33`).

Verbatim excerpt — change detection and guard (`.hooks/pre-commit:11-15`):
```sh
# Check if any files in the frontend directory have been staged
FRONTEND_CHANGES=$(git diff --cached --name-only | grep "^client/webui/frontend/")

# Only run the frontend pre-commit hook if frontend files have changed
if [ -n "$FRONTEND_CHANGES" ]; then
```

Verbatim excerpt — delegation and exit handling (`.hooks/pre-commit:18-33`):
```sh
  # Change to the frontend directory
  cd "$(git rev-parse --show-toplevel)/client/webui/frontend" || exit 1

  # Run the npm script from the frontend directory
  npm run precommit

  # Exit with the status of the npm script
  EXIT_CODE=$?
  if [ $EXIT_CODE -ne 0 ]; then
    echo "Frontend pre-commit hook failed"
    exit $EXIT_CODE
  fi
fi

# If we get here, all hooks passed
exit 0
```

| Item | Exact value (`.hooks/pre-commit:12,19,22`) |
|---|---|
| Staged-file filter | `grep "^client/webui/frontend/"` over `git diff --cached --name-only` |
| Working directory | `$(git rev-parse --show-toplevel)/client/webui/frontend` |
| Delegated command | `npm run precommit` |
| Success exit | `exit 0` |
| Delegation-failure exit | `exit $EXIT_CODE` with `EXIT_CODE=$?` |

No files in this chunk were noted as truncated; the single source file is fully shown.

**Covers:** `.hooks/pre-commit`
