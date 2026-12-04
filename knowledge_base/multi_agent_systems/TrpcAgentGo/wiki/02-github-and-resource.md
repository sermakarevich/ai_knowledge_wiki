> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# .github and .resource

**In one sentence:** `.github/` defines the repo's issue/PR templates, CI workflows, and check/benchmark scripts while `.resource/` is a `DO NOT USE` placeholder module that excludes binary assets from Go module hashing.

## Key points

- `.github/` standardizes intake with four issue templates (bug `type/bug`, feature `type/feature`, question `type/question`, proposal) plus `config.yml` links to docs and discussions (`.github/ISSUE_TEMPLATE/00-bug.md:2-5`, `.github/ISSUE_TEMPLATE/01-feature.md:2-5`, `.github/ISSUE_TEMPLATE/02-question.md:2-5`, `.github/ISSUE_TEMPLATE/03-proposal.md:6-15`, `.github/ISSUE_TEMPLATE/config.yml:1-8`).
- The PR template enforces a `package: lowercase summary` title and `What changed / Why / Testing / Notes for reviewers` sections, explicitly forbidding restating the implementation or enumerating files (`.github/PULL_REQUEST_TEMPLATE.md:5-17`, `.github/PULL_REQUEST_TEMPLATE.md:19-36`).
- Agent-loop benchmark policy is codified in `benchmarks/agentloop/`: `README.md` defines `all` / `agent-loop-core` / `agent-loop` suites, `budgets.json` sets hard `B/op` and `allocs/op` caps, and `suites.txt` maps each suite to module/package/regex rows (`.github/benchmarks/agentloop/README.md:11-18`, `.github/benchmarks/agentloop/budgets.json:1-28`, `.github/benchmarks/agentloop/suites.txt:1-15`).
- `benchguard` (`-input`, `-budgets`) parses `go test -benchmem` output and fails on missing benchmarks, over-budget `B/op` / `allocs/op`, or broken baseline-vs-candidate invariants such as zero-delta streaming-metrics history independence (`.github/scripts/benchguard/main.go:67-71`, `.github/scripts/benchguard/main.go:227-248`, `.github/scripts/benchguard/main.go:48-81`).
- Module-integrity scripts compare VCS vs working-tree zip sums, reject forbidden `v0.0.0` / placeholder / unresolvable pseudo-versions, verify sums against `sum.golang.org`, and require LFS files to live under `DO NOT USE` modules (`.github/scripts/check-current-module-sums.go:25-28`, `.github/scripts/check-go-mod-version.sh:42-61`, `.github/scripts/check-go-sumdb.sh:70-100`, `.github/scripts/check-lfs-excluded.sh:40-62`).
- PR CI (`prc.yml`) runs build, per-module `go test` with merged coverage upload to Codecov (project/patch target `85.0`), `golangci-lint` + `gofmt`/`goimports`/license checks, external-consumer import checks, sharded examples checks, and file-size/LFS guards (`.github/workflows/prc.yml:1-20`, `.github/workflows/prc.yml:128-160`, `.github/codecov.yaml:6-16`).
- Release, docs, andrepo-meta automation are split across focused workflows: `openclaw-release.yml` builds four `linux/darwin × amd64/arm64` archives on `openclaw-v*` tags, `deploy.yml` builds MkDocs on `docs/**` changes, and `update-star-history.yml` (cron `17 1 * * *`) snapshots `history.json` + `star-history.svg` onto the `star-history` branch (`.github/workflows/openclaw-release.yml:1-40`, `.github/workflows/deploy.yml:1-20`, `.github/workflows/update-star-history.yml:1-40`).
- `.resource/go.mod` is a 6-line `DO NOT USE!` module (`trpc.group/trpc-go/trpc-agent-go/.resource`, `go 1.24.4`) whose only purpose is excluding binary assets from `go.sum` hashing, and every module-discovery script explicitly skips it (`.resource/go.mod:1-6`, `.github/scripts/check-go-mod-tidy.sh:34-40`, `.github/scripts/run-go-tests.sh:42-48`).

---

## Issue and PR templates

Issue forms live in `.github/ISSUE_TEMPLATE/` (`.github/ISSUE_TEMPLATE/00-bug.md:1`, `.github/ISSUE_TEMPLATE/01-feature.md:1`, `.github/ISSUE_TEMPLATE/02-question.md:1`, `.github/ISSUE_TEMPLATE/03-proposal.md:1`):

| File | `name` | `labels` |
|---|---|---|
| `00-bug.md:2-5` | `🐛 Bug report` | `["type/bug"]` |
| `01-feature.md:2-5` | `✨ Feature request` | `["type/feature"]` |
| `02-question.md:2-5` | `❓ Question` | `["type/question"]` |
| `03-proposal.md:2-5` | `💡 Proposal` | _(none)_ |

Verbatim front matter (`00-bug.md:1-6`):

```yaml
---
name: "🐛 Bug report"
description: Create a report to help us improve
title: ''
labels: ["type/bug"]
assignees: ''
---
```

`config.yml:1-8` keeps blank issues enabled and adds two contact links:

```yaml
blank_issues_enabled: true
contact_links:
  - name: Documentation
    url: https://trpc-group.github.io/trpc-agent-go/
    about: Read guides and API usage examples before opening a question.
  - name: Discussions
    url: https://github.com/trpc-group/trpc-agent-go/discussions
    about: Ask usage questions and share ideas with the community.
```

The PR template (`PULL_REQUEST_TEMPLATE.md:5-17`) mandates the title form:

```text
package: lowercase summary
{package/a, package/b}: lowercase summary
lsc: lowercase summary
```

and the four body sections (`PULL_REQUEST_TEMPLATE.md:19-36`): `What changed`, `Why`, `Testing`, `Notes for reviewers`.

## Benchmarks: suites, budgets, runner

`benchmarks/agentloop/README.md:11-18` defines three suites:

- `all` discovers every `Benchmark*` package and runs once with `-benchtime=1x` on PRs.
- `agent-loop-core` holds small deterministic allocation regressions checked against `budgets.json`.
- `agent-loop` is core plus broader paths, compared base-vs-head with `benchstat`; main-branch runs also collect profiles.

Repro commands (`README.md:27-55`):

```bash
.github/scripts/run-go-benchmarks.sh --suite all --mode smoke --output benchmark-smoke.txt
.github/scripts/run-go-benchmarks.sh --suite agent-loop --mode measure --count 6 --benchtime 200ms --output benchmark-agent-loop.txt
.github/scripts/run-go-benchmarks.sh --suite agent-loop-core --mode measure --count 3 --benchtime 200ms --output benchmark-core.txt
go run ./.github/scripts/benchguard -input benchmark-core.txt -budgets .github/benchmarks/agentloop/budgets.json
```

`budgets.json:1-28` (version `1`) sets hard caps, e.g. zero-allocation streaming metrics plus bounded parallel-invocation views:

```json
{
  "version": 1,
  "benchmarks": [
    {
      "package": "trpc.group/trpc-go/trpc-agent-go/internal/flow/llmflow",
      "name": "BenchmarkStreamingResponseProcessorUpdateMetricsState/SummaryItems/16",
      "max_bytes_per_op": 0,
      "max_allocs_per_op": 0
    },
    {
      "package": "trpc.group/trpc-go/trpc-agent-go/internal/flow/processor",
      "name": "BenchmarkParallelInvocationView/history=256",
      "max_bytes_per_op": 4096,
      "max_allocs_per_op": 16
    }
  ]
}
```

Invariants (`budgets.json:29-44`) assert history-independence, e.g. `streaming metrics state is independent of summary history` with `max_bytes_delta: 0, max_allocs_delta: 0`, and `parallel invocation view is independent of summary history` with `max_bytes_delta: 256, max_allocs_delta: 1`.

`suites.txt:1-15` rows have the form `suite|module dir|package|benchmark regex`, e.g.:

```text
agent-loop-core|.|./internal/flow/llmflow|^BenchmarkStreamingResponseProcessorUpdateMetricsState$
agent-loop-core|.|./internal/flow/processor|^BenchmarkParallelInvocationView$
agent-loop|.|./agent|^BenchmarkCallbacksRunBeforeAgent$
```

`run-go-benchmarks.sh` flags (`run-go-benchmarks.sh:18-35`): `--repo DIR`, `--suite NAME` (`all`, `agent-loop`, `agent-loop-core`), `--mode MODE` (`smoke`, `measure`, `profile`), `--count N`, `--benchtime VALUE`, `--output FILE`, `--profile-dir DIR`, `--keep-going`. Mode defaults (`run-go-benchmarks.sh:90-105`): smoke `count=1, benchtime=1x`; measure `count=6, benchtime=200ms`; profile `count=1, benchtime=5s`. Benchmarks run with `-benchmem -cpu 1 -timeout 30m` plus `GOMAXPROCS=1` (`run-go-benchmarks.sh:230-245`).

## benchguard allocation gate

`benchguard/main.go:25` pins `const supportedConfigVersion = 1`, with config structs `config{Version, Benchmarks, Invariants}`, `budget{Package, Name, MaxBytesPerOp, MaxAllocsPerOp}`, and `invariant{... MaxBytesDelta, MaxAllocsDelta, MaxBytesRatio, MaxAllocationsRatio}` (`benchguard/main.go:29-51`).

CLI (`benchguard/main.go:67-71`):

```go
inputPath := flags.String("input", "", "Go benchmark output")
budgetPath := flags.String("budgets", "", "allocation budget JSON")
```

Both are required; success prints `benchmark allocation guard passed (%d budgets, %d invariants)` (`benchguard/main.go:72-75`, `benchguard/main.go:102-110`). `loadConfig` uses `DisallowUnknownFields`, rejects trailing second JSON values, and enforces version `1` (`benchguard/main.go:112-141`). `validateConfig` requires non-empty package/name and at least one limit per entry, and rejects duplicate budgets (`benchguard/main.go:143-171`).

Parsing (`benchguard/main.go:173-221`) tracks `pkg:` headers, strips the `-N` CPU suffix via `cpuSuffixPattern = regexp.MustCompile(`-\d+$`)`, and requires both `B/op` and `allocs/op` (`-benchmem`) metrics. Evaluation (`benchguard/main.go:223-248`) reports `missing benchmark`, `%s uses %.0f B/op, limit %.0f`, `%s uses %.0f allocs/op, limit %.0f`, and invariant growth/ratio violations using worst-of-samples maxima (`maximumMetrics`, `exceedsRatio`, `ratio`). Tests cover pass, budget violation (`2048 B/op`, `7 allocs/op`), missing benchmark, invariant growth (`grows by 64 B/op`, `grows by 1 allocs/op`), bad version, and trailing-JSON rejection (`benchguard/main_test.go:21-60`, `benchguard/main_test.go:62-160`).

## Module, dependency, and hygiene scripts

| Script | Exact flags / env | What it checks |
|---|---|---|
| `check-current-module-sums.go:25-28` / `.sh:1-26` | `-version v0.0.0`, `-revision HEAD` | Discovers `go.mod` via `git ls-files`, builds VCS zips with `modzip.CreateFromVCS`, compares `dirhash.HashZip` vs working-tree `dirhash.Hash1`; skips `DO NOT USE!` go.mods; special-cases root `LICENSE` fallback |
| `check-go-mod-tidy.sh:10-24` | `GOPROXY=https://proxy.golang.org,direct`, `GOSUMDB=sum.golang.org`, `GOPRIVATE/GONOSUMDB/GONOPROXY=example.invalid`, `GOTOOLCHAIN=auto` | Runs `go mod tidy` per module (excluding `.resource/docs/examples/test`), diffs `go.mod`/`go.sum`, skips `DO NOT USE!` with `::warning::` |
| `check-go-mod-version.sh:1-20` | `--module <go.mod>` (repeatable) | Rejects `v0.0.0-00010101000000-000000000000` and bare `v0.0.0`, resolves intra-repo requires via `go mod download -json`, validates pseudo-version commits and git-tag existence; fetches upstream tags on forks |
| `check-go-sumdb.sh:1-30` | requires `jq`; same proxy/sumdb env | For each tracked `go.mod` with a `<dir>/v*` tag, compares `go mod download -json` `.Sum`/`.GoModSum` against `https://sum.golang.org/lookup/<module>@<version>` |
| `check-lfs-excluded.sh:1-20` | _(none)_ | Collects `DO NOT USE` module roots, lists LFS files via `git lfs ls-files -n` (fallback: `git grep` for the LFS spec marker), fails if any LFS file sits outside those roots |
| `check-file-size.sh:8-12` | `CHECK_FILE_SIZE_LIMIT_BYTES` (default `1048576`), `CHECK_FILE_SIZE_COMPARE_RANGE`, `CHECK_FILE_SIZE_BASE_REF`, `CHECK_FILE_SIZE_BEFORE_SHA` | Resolves change scope (explicit range → `GITHUB_BASE_REF` merge-base → push `before` SHA → `HEAD^..HEAD` → `git ls-files`), enforces a uniform per-file byte limit with `::error file=<path>::` annotations |
| `check-external-consumer.sh:1-35` | `--module <go.mod>` (repeatable), `CGO_ENABLED=0` | Lists non-`internal`, non-`main` packages with Go files via `go list -f '{{.ImportPath}}{{"\t"}}{{.Name}}...'`, generates a blank-import `consumer_test.go`, applies `-replace <module>=<dir>` for all repo modules, runs `go mod tidy` + `go test ./...` |
| `check-examples.sh:1-30` / `check-examples-build.sh:1-20` | sharded by `EXAMPLES_SHARD_INDEX` / `EXAMPLES_SHARD_TOTAL` via `examples-modules.sh` | Rejects `trpc.group/trpc-go/trpc-agent-go/internal` imports, requires `go mod tidy`-clean `go.mod`/`go.sum`, then `go build ./...` (build script forces `CGO_ENABLED=0`, defaults `-mod=readonly`) |
| `examples-modules.sh:1-60` | `EXAMPLES_SHARD_INDEX` (default `0`), `EXAMPLES_SHARD_TOTAL` (default `1`) | Weight = `go.sum` line count (min `1`); greedy heaviest-first shard assignment; helpers `examples_module_rel_path/name/path/group_name/weight` |
| `run-go-tests.sh:1-40` | `--module <go.mod>` (repeatable) | Runs `go test -coverprofile=coverage.out ./...` per module (skipping `.resource/docs/examples/test` and `DO NOT USE!`), rewrites module-qualified paths to repo-relative via embedded Python, merges into `coverage.out` |

## Workflows and repo metadata

`codecov.yaml:1-16` ignores `.github/scripts/**`, `examples/**`, `openclaw/examples/**`; sets `precision: 5`, `range: [85.0, 90.0]`, project target `85.0` with `threshold: 1%` on `^main$`, and patch target `85.0` with `threshold: 0%`.

`benchmark-main.yml:1-20` runs on `push: branches: [main]` plus `workflow_dispatch` (repo-guarded to `trpc-group/trpc-agent-go`), with `ROOT_GO_VERSION: "1.21"`: measure `agent-loop` (`--count 10 --benchtime 1s`), summarize with `benchstat`, profile `agent-loop-core` (`--benchtime 5s`), and upload `benchmark-main.txt`, `benchstat-main.txt`, `benchmark-profile.txt`, `benchmark-profiles/` for 30 days (`benchmark-main.yml:29-72`).

`cla.yml:1-12` triggers on `issue_comment: [created]` and `pull_request_target: [opened, closed, synchronize, reopened]` with `actions/write, contents/write, pull-requests/write, statuses/write`, running `contributor-assistant/github-action@v2.6.1` against `trpc-group/cla-database` signatures path `signatures/${{ github.event.repository.name }}-${{ github.repository_id }}/cla.json` with allowlist `cursoragent` (`cla.yml:19-32`).

`deploy.yml:1-20` triggers on `push: branches: [main]` with `paths: [docs/**, mkdocs.yml]` plus dispatch; sparse-checks out `docs` with `lfs: true`, installs `docs/mkdocs/assets/requirements.txt`, runs `mkdocs build --strict --verbose --site-dir public -f docs/mkdocs.yml`, and publishes `./docs/public` via `peaceiris/actions-gh-pages@v3` (`deploy.yml:21-39`).

`module-sum-check.yml:1-20` is `workflow_dispatch`-only with `contents: read`: checkout with `lfs: true`, Go `1.21`, then `bash .github/scripts/check-lfs-excluded.sh` and `bash .github/scripts/check-current-module-sums.sh`.

`openclaw-release.yml:1-25` triggers on `push: tags: [openclaw-v*]` plus dispatch input `version`; `prepare` normalizes to `v*` and `tag=openclaw-<version>`; the matrix builds `linux/amd64`, `linux/arm64` (via `golang:1.24-bullseye` docker), `darwin/amd64`, `darwin/arm64` with `openclaw/release.sh build --version … --target …`, uploads `openclaw/dist/<version>/*.tar.gz`, then `assemble` + `softprops/action-gh-release@v2` with `generate_release_notes: true` (`openclaw-release.yml:26-124`).

`prc.yml:1-20` (`Pull Request Check`) triggers on `pull_request`, `merge_group`, `push: branches: [main]`, and dispatch, with `ROOT_GO_VERSION: "1.21"` and `EXAMPLES_GO_VERSION: "1.24.6"`. Visible jobs (`prc.yml:21-160`) include `build` (`go build -v ./...`), `discover-go-modules` (finds `go.mod` excluding `.resource/docs/examples/test` and `DO NOT USE!`, emits a JSON matrix), per-module `go test` via `run-go-tests.sh --module …` with per-module and merged coverage artifacts, `e2e` (`cd test; go test ./...`), Codecov upload (`flags: unittests`), and lint (`golangci-lint`, `gofmt -r 'interface{} -> any' -l .`, `goimports -l .`, Tencent license-header check). The chunk's `prc.yml` dump is truncated after `check-` (`prc.yml:160+`), so remaining jobs past `check-lfs-excluded` are not visible in this source.

`update-star-history` automation: `update-star-history.mjs` supports `bootstrap|snapshot OWNER/REPO HISTORY_FILE SVG_FILE` and `test` modes (`update-star-history.mjs:14-18`), fetching via `gh api` (`repos/<repo>/stargazers?per_page=100`, `star+json`) and rendering a `960×650` SVG with `filter id="rough"` (`update-star-history.mjs:22-60`, `update-star-history.mjs:150-230`); the chunk's `.mjs` dump is truncated mid-`selfTest` (`update-star-history.mjs:~185+`). `star-history-seed.json:1-6` pins `repository: trpc-group/trpc-agent-go`, `updated: 2026-07-28`, and a `points[]` of `{date, stars}` entries ending at `2026-07-28: 1601 stars` (`star-history-seed.json:3-306`). `update-star-history.yml:1-20` runs on `main`-branch pushes touching the generator/seed/workflow, on cron `17 1 * * *`, and on dispatch; it runs the generator `test`, stages the `star-history` branch worktree (or orphans it from the seed), writes `snapshot … history.json star-history.svg`, and pushes `chore: update star history [skip ci]` (`update-star-history.yml:36-81`).

`social-preview.html:1-10` is a fixed `1280×640` canvas (`html, body { width: 1280px; height: 640px; }`) advertising `github.com/trpc-group/trpc-agent-go`, `tRPC-Agent-Go`, `Production-ready LLM agents in Go`, capability chips (`Graph workflows`, `Tool calling`, `Memory`, `A2A`, `AG-UI`, `MCP`, `Evaluation`), and the footer `Compose agents from real Go code, then ship them with production integrations.` (`social-preview.html:150-175`).

## .resource placeholder module

`.resource/go.mod:1-6`, verbatim:

```go
// DO NOT USE! This module exists solely to exclude binary assets from the main repository.
// This avoids affecting the hash calculation in go.sum.
module trpc.group/trpc-go/trpc-agent-go/.resource

go 1.24.4
```

**Covers:** `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/benchmarks/agentloop/`, `.github/codecov.yaml`, `.github/scripts/benchguard/`, `.github/scripts/check-current-module-sums.go`, `.github/scripts/check-current-module-sums.sh`, `.github/scripts/check-examples-build.sh`, `.github/scripts/check-examples.sh`, `.github/scripts/check-external-consumer.sh`, `.github/scripts/check-file-size.sh`, `.github/scripts/check-go-mod-tidy.sh`, `.github/scripts/check-go-mod-version.sh`, `.github/scripts/check-go-sumdb.sh`, `.github/scripts/check-lfs-excluded.sh`, `.github/scripts/examples-modules.sh`, `.github/scripts/run-go-benchmarks.sh`, `.github/scripts/run-go-tests.sh`, `.github/scripts/update-star-history.mjs`, `.github/social-preview.html`, `.github/star-history-seed.json`, `.github/workflows/`, `.resource/go.mod`
