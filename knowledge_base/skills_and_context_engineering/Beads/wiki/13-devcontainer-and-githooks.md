> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .devcontainer and .githooks

**In one sentence:** `.devcontainer` builds a ready-to-code Go environment with `bd` built from source and hooks installed, while `.githooks` holds the repo's own git hooks: Go format/lint on commit, a release-tag version check on push, and a timeout-guarded call into `bd hooks run` for every hook.

## Key points

- The devcontainer uses the image `mcr.microsoft.com/devcontainers/go:2-1.24-bookworm`, the git feature, and the `golang.go` VS Code extension (`.devcontainer/devcontainer.json:3-15`).
- After the container is created, `postCreateCommand` runs `bash .devcontainer/setup.sh`, and the container runs as `vscode` (`.devcontainer/devcontainer.json:24,26`).
- The host `.gitconfig` is bind-mounted into `/home/vscode/.gitconfig`, so the git identity carries over (`.devcontainer/devcontainer.json:28-30`, `.devcontainer/README.md:53`).
- `setup.sh` persists `gms_pure_go` in `GOFLAGS`, sources `.buildflags`, builds `bd`, installs it to `/usr/local/bin/bd`, runs `bd init --quiet` only if `.beads/beads.db` is missing, installs git hooks, and downloads Go modules (`.devcontainer/setup.sh:4-54`).
- `.githooks/pre-commit` formats staged Go files with a `go.mod`-pinned gofmt, re-stages them, and runs golangci-lint v2.10.1 with `--fix` and `--new-from-rev=HEAD`, blocking on remaining issues (`.githooks/pre-commit:10-44`).
- `.githooks/pre-push` refuses to push a `refs/tags/v[0-9]*` tag when `scripts/check-versions.sh --expect <version>` fails; `--no-verify` bypasses it (`.githooks/pre-push:2-10,25-56`).
- All five hooks (`post-checkout`, `post-merge`, `pre-commit`, `pre-push`, `prepare-commit-msg`) end with the same "BEADS INTEGRATION v1.3.0" block. It runs `bd hooks run <hook>` with `BD_GIT_HOOK=1` and a default 300 s timeout (`BEADS_HOOK_TIMEOUT`) (`.githooks/post-checkout:2-59`, `.githooks/pre-commit:47-104`, `.githooks/pre-push:60-117`).
- The beads block treats a timeout as non-fatal (exit 124 for coreutils, 142 for perl) and also treats exit code 3 ("database not initialized") as non-fatal. Any other non-zero exit is passed through (`.githooks/post-checkout:49-57`).

---

## .devcontainer/devcontainer.json

Key fields (`.devcontainer/devcontainer.json:2-30`):

| Field | Value |
|---|---|
| `name` | `beads Development Container` |
| `image` | `mcr.microsoft.com/devcontainers/go:2-1.24-bookworm` |
| `features` | `ghcr.io/devcontainers/features/git:1` with `"version": "latest"` |
| VS Code extension | `golang.go` |
| VS Code settings | `go.toolsManagement.checkForUpdates: "local"`, `go.useLanguageServer: true`, `go.gopath: "/go"` |
| `postCreateCommand` | `bash .devcontainer/setup.sh` |
| `remoteUser` | `vscode` |
| `mounts` | `source=${localEnv:HOME}${localEnv:USERPROFILE}/.gitconfig,target=/home/vscode/.gitconfig,type=bind,consistency=cached` |

The README says the environment has "Go 1.23" (`.devcontainer/README.md:5`), but the image tag is `go:2-1.24-bookworm` (`.devcontainer/devcontainer.json:3`). The source does not reconcile these two.

## .devcontainer/setup.sh

The script starts with `set -e` (`.devcontainer/setup.sh:2`). First it persists the build tag into the `go env` config, so a bare `go build` or `go test` from a shell that never sourced `.buildflags` still gets it (`.devcontainer/setup.sh:4-9`):

```bash
PERSISTED_GOFLAGS="$(go env GOFLAGS)"
if [[ "$PERSISTED_GOFLAGS" != *gms_pure_go* ]]; then
  if [[ "$PERSISTED_GOFLAGS" == *-tags=* ]]; then
    # Merge into the existing -tags value instead of appending a second
    # -tags flag: Go does not merge repeated -tags flags, so a second one
    # would silently replace the first and disable the existing tags.
    PERSISTED_GOFLAGS="$(printf '%s' "$PERSISTED_GOFLAGS" | sed -E 's/-tags=([^[:space:]]*)/-tags=\1,gms_pure_go/')"
  else
    PERSISTED_GOFLAGS="${PERSISTED_GOFLAGS:+$PERSISTED_GOFLAGS }-tags=gms_pure_go"
  fi
  go env -w GOFLAGS="$PERSISTED_GOFLAGS"
fi
```
(`.devcontainer/setup.sh:11-22`)

The value is read before `.buildflags` is sourced, because that export would otherwise shadow the on-disk value (`.devcontainer/setup.sh:7-9`). The comments reference `engdocs/ICU-POLICY.md` and `make doctor-build` (`.devcontainer/setup.sh:4-5`).

Then the remaining steps run in order:

| Step | Code | Lines |
|---|---|---|
| Source canonical flags (`GOFLAGS=-tags=gms_pure_go`, `CGO_ENABLED=1`) | `source "$(dirname "$0")/../.buildflags"` | `.devcontainer/setup.sh:24-26` |
| Build | `go build -o bd ./cmd/bd` | `.devcontainer/setup.sh:29` |
| Install | `sudo mv bd /usr/local/bin/bd`; `sudo chmod +x /usr/local/bin/bd` | `.devcontainer/setup.sh:32-33` |
| Verify | `bd version` | `.devcontainer/setup.sh:36` |
| Init (only if `.beads/beads.db` is absent) | `bd init --quiet`, otherwise prints "bd already initialized" | `.devcontainer/setup.sh:39-43` |
| Git hooks | runs `bash examples/git-hooks/install.sh` if present, else warns and skips | `.devcontainer/setup.sh:46-51` |
| Dependencies | `go mod download` | `.devcontainer/setup.sh:54` |

## .devcontainer/README.md

- It lists the contents: Go environment, `bd` built from source, hooks installed, dependencies (`.devcontainer/README.md:3-7`).
- It describes two ways to start: GitHub Codespaces ("~2-3 minutes" build) and VS Code Remote Containers "Reopen in Container" (`.devcontainer/README.md:12-24`).
- It lists the verification commands `bd --version`, `bd ready`, `bd stats` (`.devcontainer/README.md:38-48`).
- Troubleshooting (`.devcontainer/README.md:60-74`):
  - `bd` not found: run `bash .devcontainer/setup.sh`.
  - Hooks not working: check `ls -la .git/hooks/`, or run `bash examples/git-hooks/install.sh`.
  - Build fails: check the logs, make sure Docker/Podman is running, and rebuild the container.
- Related issues: GitHub #229 "Git hooks not available in devcontainers", and `bd-ry1u` "Publish official devcontainer configuration" (`.devcontainer/README.md:77-78`).

## .githooks/pre-commit

Header: auto-format with gofmt and lint with golangci-lint; "Installed via: git config core.hooksPath .githooks"; `make install` sets `hooksPath` automatically (`.githooks/pre-commit:2-4`). The script uses `set -euo pipefail` (`.githooks/pre-commit:6`).

Only staged Go files (Added, Copied, Modified) are checked. There is no early exit, so the beads section still runs for non-Go commits (`.githooks/pre-commit:8-10`):

```bash
staged_go_files=$(git diff --cached --name-only --diff-filter=ACM -- '*.go')
```

When Go files are staged (`.githooks/pre-commit:11-45`):

- **Pinned linter.** `GOLANGCI_LINT="go run github.com/golangci/golangci-lint/v2/cmd/golangci-lint@v2.10.1"`. It is built from source so it is never a stale global binary, and it is pinned to the version CI uses (`.github/workflows/{pr,main}.yml`) (`.githooks/pre-commit:12-14`).
- **Pinned toolchain.** `go_toolchain="go$(awk '$1 == "go" { print $2; exit }' go.mod)"` (`.githooks/pre-commit:24`). The comments explain that locally `GOTOOLCHAIN` defaults to `auto`. A `pkg@version` build would then honour golangci-lint's own toolchain directive, downgrade to go1.25.12, and fail at config load (`.githooks/pre-commit:16-23`). If `go.mod` has no `go` directive, the hook exits 1 with `pre-commit: no go directive in go.mod; cannot pin the lint toolchain` (`.githooks/pre-commit:25-28`).
- **Pinned gofmt.** `gofmt_bin="$(./scripts/ci/gofmt-bin.sh)"`, then `xargs "$gofmt_bin" -w` and `xargs git add` on the staged files. A bare PATH gofmt could rewrite files into a form CI's gofmt rejects (`.githooks/pre-commit:30-36`).
- **Lint with auto-fix.** `CGO_ENABLED=0 GOTOOLCHAIN="$go_toolchain" $GOLANGCI_LINT run --new-from-rev=HEAD --fix || exit 1`. `CGO_ENABLED=0` avoids typecheck failures from CGO-only dependencies such as `dolthub/go-icu-regex` (`.githooks/pre-commit:38-41`).
- **Re-stage** linter fixes with `xargs git add` (`.githooks/pre-commit:43-44`).

The beads block follows, running `bd hooks run pre-commit "$@"` (`.githooks/pre-commit:47-104`).

## .githooks/pre-push

Purpose: when pushing a release tag (`refs/tags/v*`), refuse the push if version constants disagree. The comment cites the 1.0.5 release that left main red (`.githooks/pre-push:2-5`). Bypass with `git push --no-verify` (`.githooks/pre-push:10`).

Flow (`.githooks/pre-push:16-58`):

1. Git feeds `<local ref> <local sha> <remote ref> <remote sha>` lines on stdin. The hook captures them with `push_refs="$(cat)"` so the chained beads hook still sees them (`.githooks/pre-push:14-16`).
2. It scans for `refs/tags/v[0-9]*` and sets `pushing_version_tag=1` (`.githooks/pre-push:19-23`).
3. If a version tag is pushed and `scripts/check-versions.sh` is executable, it runs `./scripts/check-versions.sh --expect "$tag_version"` from the repo root. An older checkout without the script is skipped rather than blocked (`.githooks/pre-push:25-36`).
4. On failure it prints a message by checker exit status and then `exit 1` (`.githooks/pre-push:36-50`):

| Checker exit | Message |
|---|---|
| `1` | `Refusing to push release tag v$tag_version: versions are inconsistent.` |
| `3` | `...the tag does not match this checkout's release version.` Do NOT re-run `update-versions.sh`; push only the tag matching this checkout (see `CONTRIBUTING.md`). |
| other | `...version checker unavailable or failed (exit $checker_status).` Check the Go toolchain and checker diagnostics. |

5. It restores stdin for the beads block with `exec < <(printf '%s\n' "$push_refs")` (`.githooks/pre-push:58`).
6. The beads block runs `bd hooks run pre-push "$@"` (`.githooks/pre-push:60-117`).

## The shared beads integration block

`post-checkout`, `post-merge`, and `prepare-commit-msg` are only this block, in `#!/usr/bin/env sh` scripts. `pre-commit` and `pre-push` are `bash` scripts that run it after their own logic (`.githooks/post-checkout:1-59`, `.githooks/post-merge:1-59`, `.githooks/prepare-commit-msg:1-59`). Only the hook name differs between files. It sits between these markers (`.githooks/post-checkout:2-3,59`):

```sh
# --- BEGIN BEADS INTEGRATION v1.3.0 ---
# This section is managed by beads. Do not remove these markers.
...
# --- END BEADS INTEGRATION v1.3.0 ---
```

Behaviour, shown with `post-checkout` (the same lines appear in the other hooks):

| Stage | Behaviour | Lines (`.githooks/post-checkout`) |
|---|---|---|
| Guard | Runs only if `command -v bd` succeeds; exports `BD_GIT_HOOK=1` | 4-5 |
| Timeout value | `_bd_timeout=${BEADS_HOOK_TIMEOUT:-300}`. Non-numeric, empty, or all-zero values print `beads: invalid BEADS_HOOK_TIMEOUT; using 300 seconds` and fall back to 300 | 6-15 |
| Backend detection | Tries `timeout` then `gtimeout`. Accepts only versions starting `timeout (GNU coreutils) ` or `timeout (uutils coreutils) ` | 16-26 |
| Run (coreutils) | `"$_bd_timeout_command" -- "$_bd_timeout" bd hooks run post-checkout "$@"` | 27-33 |
| Run (perl fallback) | `perl -e 'alarm shift; exec @ARGV' -- "$_bd_timeout" bd hooks run post-checkout "$@"` | 34-40 |
| Run (no timeout) | Warns `running without timeout; install coreutils or perl to enable BEADS_HOOK_TIMEOUT`, then runs `bd hooks run post-checkout "$@"` | 41-48 |
| Timeout handling | Exit 124 (coreutils) or 142 (perl) prints `timed out after ${_bd_timeout}s — continuing without beads` and sets exit to 0 | 49-52 |
| Uninitialized DB | Exit 3 prints `database not initialized — skipping hook` and sets exit to 0 | 53-56 |
| Other failure | `if [ "$_bd_exit" -ne 0 ]; then exit "$_bd_exit"; fi` | 57 |

Per-file differences (hook name in the `bd hooks run <name>` call):

| File | Hook name run | Shebang | Own logic before beads block |
|---|---|---|---|
| `.githooks/post-checkout` | `post-checkout` | `sh` | none |
| `.githooks/post-merge` | `post-merge` | `sh` | none |
| `.githooks/prepare-commit-msg` | `prepare-commit-msg` | `sh` | none |
| `.githooks/pre-commit` | `pre-commit` | `bash` | gofmt and golangci-lint (lines 10-44) |
| `.githooks/pre-push` | `pre-push` | `bash` | release-tag version check (lines 16-58) |

**Covers:** `.devcontainer/README.md`, `.devcontainer/devcontainer.json`, `.devcontainer/setup.sh`, `.githooks/post-checkout`, `.githooks/post-merge`, `.githooks/pre-commit`, `.githooks/pre-push`, `.githooks/prepare-commit-msg`. No files in the chunk were truncated.
