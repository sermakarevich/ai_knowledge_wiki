> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .husky
**In one sentence:** The `.husky` component is a single `pre-commit` hook that formats staged files with Prettier, auto-fixes them with ESLint, conditionally runs changeset-validation fixtures, and scans staged content for secrets with trufflehog.
## Key points
- The hook runs Prettier in write mode over staged `ACMR`-filtered files with `--write --ignore-unknown`, then re-stages with `git update-index --again` (`.husky/pre-commit:10`, `.husky/pre-commit:11`).
- The hook runs ESLint with `--fix` over the same staged file list and re-stages the fixes with `git update-index --again` (`.husky/pre-commit:14`, `.husky/pre-commit:15`).
- Staged-file enumeration uses `git diff --cached --name-only --diff-filter=ACMR` with space-escaping via `sed 's| |\\ |g'` (`.husky/pre-commit:10`, `.husky/pre-commit:14`).
- Changeset-validation fixtures run only when staged paths match `^\.agents/skills/changeset-validation/`, via `bash .agents/skills/changeset-validation/scripts/run-fixtures.sh` (`.husky/pre-commit:18`, `.husky/pre-commit:20`, `.husky/pre-commit:23`).
- The changeset path check prefers `rg -q` when `rg` is installed and falls back to `grep -Eq` otherwise (`.husky/pre-commit:22`, `.husky/pre-commit:27`).
- The secrets check is skipped under CI by testing `[ -z "$CI" ]` and `[ -z "$GITHUB_ACTIONS" ]` (`.husky/pre-commit:33`).
- When trufflehog is missing locally the hook prints an install hint and aborts with `exit 1` instead of silently skipping (`.husky/pre-commit:34`, `.husky/pre-commit:39`).
- The trufflehog scan materializes staged blobs via `git checkout-index` into a `mktemp -d` directory with cleanup `trap`, then runs `trufflehog --no-update --fail filesystem --max-symlink-depth=0` (`.husky/pre-commit:41`, `.husky/pre-commit:45`).
---
## pre-commit hook
Runs sequentially on every commit: format, lint, conditional fixture run, secrets scan.

Verbatim flow (`.husky/pre-commit:9-46`):
```
# Run prettier on staged files.
pnpm prettier $(git diff --cached --name-only --diff-filter=ACMR | sed 's| |\\ |g') --write --ignore-unknown
git update-index --again

# Run lint on staged files.
pnpm eslint $(git diff --cached --name-only --diff-filter=ACMR | sed 's| |\\ |g') --fix
git update-index --again

# Run changeset-validation fixtures when the skill changes.
run_changeset_fixtures_if_needed() {
  bash .agents/skills/changeset-validation/scripts/run-fixtures.sh
}

if command -v rg >/dev/null 2>&1; then
  if git diff --cached --name-only --diff-filter=ACMR | rg -q '^\.agents/skills/changeset-validation/'; then
    run_changeset_fixtures_if_needed
  fi
else
  if git diff --cached --name-only --diff-filter=ACMR | grep -Eq '^\.agents/skills/changeset-validation/'; then
    run_changeset_fixtures_if_needed
  fi
fi

# Check for secrets.
if [ -z "$CI" ] && [ -z "$GITHUB_ACTIONS" ]; then
  if ! command -v trufflehog >/dev/null 2>&1; then
    echo "trufflehog' is not installed or not in your PATH."
    echo "Download it from: https://github.com/trufflesecurity/trufflehog"
    echo "Skipping secrets check due to missing trufflehog."
    exit 1
  fi

  staged_dir=$(mktemp -d)
  trap 'rm -rf "$staged_dir"' EXIT HUP INT TERM
  git diff --cached --name-only --diff-filter=ACMR -z |
    git checkout-index --stdin -z --prefix="$staged_dir/"
  trufflehog --no-update --fail filesystem --max-symlink-depth=0 "$staged_dir"
fi
```

| Command / flag | Exact value | Purpose |
|---|---|---|
| `git diff --cached --name-only --diff-filter=ACMR` | staged added/copied/modified/renamed paths | Limits Prettier, ESLint, and secret scan to staged changes (`.husky/pre-commit:10`) |
| `pnpm prettier ... --write --ignore-unknown` | `--write --ignore-unknown` | Formats staged files in place, ignoring unknown types (`.husky/pre-commit:10`) |
| `pnpm eslint ... --fix` | `--fix` | Auto-fixes lint issues in staged files (`.husky/pre-commit:14`) |
| `git update-index --again` | `--again` | Re-stages tool-modified files after each step (`.husky/pre-commit:11`) |
| `bash .agents/skills/changeset-validation/scripts/run-fixtures.sh` | full script path | Fixture runner invoked only on skill-path changes (`.husky/pre-commit:20`) |
| `trufflehog --no-update --fail filesystem --max-symlink-depth=0 "$staged_dir"` | `--no-update --fail filesystem --max-symlink-depth=0` | Fails the commit on secrets found in staged snapshot without self-updating (`.husky/pre-commit:45`) |

No truncated files were noted in the chunk; the page covers the single complete 39-line source file shown.

**Covers:** `.husky/pre-commit`
