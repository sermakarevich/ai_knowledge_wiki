[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# scripts
**In one sentence:** The `scripts/` component provides bash helpers that validate plan files, wrap Go release-note commands, refresh the LLM price snapshot, and gate CI on HTTP health.
## Key points
- `scripts/check-plan-status.sh` scans `docs/plans/*.org` and `*.md` via `plans_dir="${repo_root}/docs/plans"` and fails when the directory is missing (scripts/check-plan-status.sh:13-39).
- The same checker parses Org `#+TITLE:`/`#+STATUS:` with `read_org_metadata` and Markdown front-matter plus `# ` headings with `read_markdown_metadata` (scripts/check-plan-status.sh:71-136).
- It counts checklist items with `read_checklist_counts`, matching `[-+*]` or numbered list items containing `[Xx ]`, and prints a `Plan / Status / Progress / Title` table (scripts/check-plan-status.sh:138-154).
- It enforces that `status` is one of `Draft`, `Active`, `Paused`, `Done`, `Cancelled`, and that all-done checklists are `Done`/`Cancelled` while open checklists are not `Done` (scripts/check-plan-status.sh:210-225).
- The five `scripts/release/*` wrappers each `cd` to the repo root and delegate to `go run ./tools/release-notes` with subcommands `build`, `collect`, `prerelease-command`, `pr-body`, and `prerelease-version` (scripts/release/build-release-notes:6-9).
- `scripts/update-model-prices.sh` downloads the LiteLLM price JSON from `raw.githubusercontent.com/BerriAI/litellm` to `pkg/tracing/metadata/extractors/model_prices.json` and then slims it with `go run ./tools/model-prices -in` (scripts/update-model-prices.sh:21-28).
- `scripts/wait-for-healthy.sh` polls `curl -fsS "$url"` once per second for `max_seconds="${3:-10}"` with usage `wait-for-healthy.sh <name> <url> [max_seconds]` and exits 1 when the endpoint never succeeds (scripts/wait-for-healthy.sh:41-57).
---
## Plan status checker
Validates and reports plan metadata and checklist progress for `docs/plans`:

```bash
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
plans_dir="${repo_root}/docs/plans"
```

```bash
plans=("${plans_dir}"/*.org "${plans_dir}"/*.md)
```

Status color mapping in `colorize_status()` (scripts/check-plan-status.sh:41-53):

| Status | Color |
|---|---|
| `Draft` | blue |
| `Active` | yellow |
| `Paused` | magenta |
| `Done` | green |
| `Cancelled` | dim |
| other | red (invalid) |

Progress color mapping in `colorize_progress()` (scripts/check-plan-status.sh:55-69):

| Condition | Color |
|---|---|
| `total == 0` | dim |
| `complete == total` | green |
| `complete == 0` | dim |
| otherwise | yellow |

Validation rules emitted to stderr (scripts/check-plan-status.sh:193-236):

```bash
title="(missing title)"          # when read_org_metadata / read_markdown_metadata returns empty title
status="(missing)"               # when status field is empty
# invalid status in <filename>: <status>
# expected Done or Cancelled in <filename>: all checklist items are done
# expected Draft, Active, Paused, or Cancelled in <filename>: checklist still has open items
```

Exits `1` when no plan files are found or `failures > 0`, otherwise prints `plan status check passed.` (scripts/check-plan-status.sh:228-240).

## Release wrappers
Five thin wrappers in `scripts/release/` share the same shape (scripts/release/build-release-notes:1-9):

```bash
#!/usr/bin/env bash
set -euo pipefail
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${repo_root}"
go run ./tools/release-notes <subcommand> "$@"
```

| Wrapper file | Delegated subcommand |
|---|---|
| `scripts/release/build-release-notes` | `go run ./tools/release-notes build "$@"` (scripts/release/build-release-notes:8) |
| `scripts/release/collect-pr-notes` | `go run ./tools/release-notes collect "$@"` (scripts/release/collect-pr-notes:8) |
| `scripts/release/parse-prerelease-command` | `go run ./tools/release-notes prerelease-command "$@"` (scripts/release/parse-prerelease-command:8) |
| `scripts/release/render-release-pr-body` | `go run ./tools/release-notes pr-body "$@"` (scripts/release/render-release-pr-body:8) |
| `scripts/release/select-prerelease-version` | `go run ./tools/release-notes prerelease-version "$@"` (scripts/release/select-prerelease-version:8) |

## Model-price refresh
Refreshes the embedded LLM pricing snapshot used by `pkg/tracing/metadata/extractors` for AI cost estimation from the MIT-licensed LiteLLM source (scripts/update-model-prices.sh:11-16):

```bash
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
dest="${repo_root}/pkg/tracing/metadata/extractors/model_prices.json"
src_url="https://raw.githubusercontent.com/BerriAI/litellm/refs/heads/litellm_internal_staging/model_prices_and_context_window.json"
curl -sSfL "${src_url}" -o "${dest}"
(cd "${repo_root}" && go run ./tools/model-prices -in "${dest}")
```

Instructs the operator to run `go test ./pkg/tracing/metadata/extractors/...` to verify the update (scripts/update-model-prices.sh:30).

## Health waiter
Replaces blind `sleep N` waits in CI by polling an HTTP endpoint until success (scripts/wait-for-healthy.sh:37-40):

```bash
# Usage: wait-for-healthy.sh <name> <url> [max_seconds]
name="$1"
url="$2"
max_seconds="${3:-10}"
for i in $(seq 1 "$max_seconds"); do
  if curl -fsS "$url" >/dev/null 2>&1; then
    echo "$name is ready (after ${i}s): $url"
    exit 0
  fi
  sleep 1
done
echo "ERROR: $name failed to become healthy after ${max_seconds}s: $url" >&2
exit 1
```

**Covers:** `scripts/check-plan-status.sh`, `scripts/release/build-release-notes`, `scripts/release/collect-pr-notes`, `scripts/release/parse-prerelease-command`, `scripts/release/render-release-pr-body`, `scripts/release/select-prerelease-version`, `scripts/update-model-prices.sh`, `scripts/wait-for-healthy.sh`
