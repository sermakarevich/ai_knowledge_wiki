> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .vite-hooks
**In one sentence:** The `.vite-hooks` component provides a Git pre-commit hook that skips staged checks during in-progress Git operations and otherwise runs `vp staged`.
## Key points
- The component consists of a single 19-line POSIX shell script at `.vite-hooks/pre-commit` (`.vite-hooks/pre-commit:1-19`).
- The script starts with `#!/bin/sh` and enables strict mode via `set -eu` (`.vite-hooks/pre-commit:1-2`).
- It defines a `git_path()` helper that forwards its `$1` argument to `git rev-parse --git-path "$1"` (`.vite-hooks/pre-commit:4-6`).
- It detects an in-progress merge, cherry-pick, revert, squash, or rebase by testing `MERGE_HEAD`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `SQUASH_MSG`, `rebase-merge`, and `rebase-apply` via `git_path` (`.vite-hooks/pre-commit:8-13`).
- When any such operation is in progress it prints `Git operation in progress, skipping staged checks; CI validates the result.` and exits `0` (`.vite-hooks/pre-commit:14-15`).
- On the normal path it closes with `fi` and then runs `vp staged` as the staged-checks entrypoint (`.vite-hooks/pre-commit:16-18`).
---
## pre-commit
Guard clause for in-progress Git operations with verbatim logic (`.vite-hooks/pre-commit:8-16`):

```sh
if [ -f "$(git_path MERGE_HEAD)" ] || \
   [ -f "$(git_path CHERRY_PICK_HEAD)" ] || \
   [ -f "$(git_path REVERT_HEAD)" ] || \
   [ -f "$(git_path SQUASH_MSG)" ] || \
   [ -d "$(git_path rebase-merge)" ] || \
   [ -d "$(git_path rebase-apply)" ]; then
    echo "Git operation in progress, skipping staged checks; CI validates the result."
    exit 0
fi
```

Helper and entrypoint with exact parameter name `$1` (`.vite-hooks/pre-commit:4-6`) and final command (`.vite-hooks/pre-commit:18`):

```sh
git_path() {
    git rev-parse --git-path "$1"
}
```

```sh
vp staged
```

| Config / flag | Value / meaning (`.vite-hooks/pre-commit:1-13`) |
|---|---|
| `#!/bin/sh` | POSIX shell interpreter for the hook |
| `set -eu` | Exit on error (`-e`) and on unset variables (`-u`) |
| `git_path "$1"` | Resolves a git-dir-relative path via `git rev-parse --git-path` |
| `-f` tests | File-exists checks for `MERGE_HEAD`, `CHERRY_PICK_HEAD`, `REVERT_HEAD`, `SQUASH_MSG` |
| `-d` tests | Directory-exists checks for `rebase-merge`, `rebase-apply` |

**Covers:** `.vite-hooks/pre-commit`
