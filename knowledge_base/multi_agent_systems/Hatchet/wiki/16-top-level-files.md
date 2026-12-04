> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Root-level files define formatting, linting, commit/release, local dev proxying and task running for the hatchet-dev/hatchet monorepo.
## Key points
- `.editorconfig` forces LF endings, final newline, UTF-8, tab indent for `*.go` and 2-space indent for TS/JS/JSON/CSS/HTML/YAML (`.editorconfig:9`, `.editorconfig:12`, `.editorconfig:17`, `.editorconfig:20`).
- `.golangci.yml` (v2 config) enables exactly nine linters (`errcheck`, `gocritic`, `gosec`, `govet`, `ineffassign`, `revive`, `staticcheck`, `unconvert`, `unused`) and `gofmt`+`goimports` with `local-prefixes: github.com/hatchet-dev/hatchet` (`.golangci.yml:197`, `.golangci.yml:200`, `.golangci.yml:273`, `.golangci.yml:278`).
- `.gitattributes` marks examples/docs/sdks paths as non-detectable and marks sqlc (`pkg/repository/sqlcv1/**/*.sql.go`), OpenAPI gen, and SDK generated clients as `linguist-generated=true` (`.gitattributes:28`, `.gitattributes:38`, `.gitattributes:41`).
- `.pre-commit-config.yaml` plus `commitlint.config.js` enforce conventional commits (`build,chore,ci,deprecate,docs,feat,fix,refactor,revert,style,test,perf`), 120-char header limit, changelog-sync hooks, and a `golangci-lint` hook on changed packages (`.pre-commit-config.yaml:298`, `.commitlint.config.js:536`, `.commitlint.config.js:554`, `.pre-commit-config.yaml:336`).
- `Caddyfile` plus `docker-compose.infra.yml` / `docker-compose.release.yml` wire local and release runtimes: `reverse_proxy localhost:8080` for `/api/*`, `localhost:5173` for `/*`, `h2c://127.0.0.1:7070` for gRPC, Prometheus/Grafana/HyperDX sidecars, and `hatchet-migrate`/`hatchet-admin`/`hatchet-engine`/`hatchet-api` images pinned to `${LATEST_TAG}` (`Caddyfile:419`, `Caddyfile:423`, `Caddyfile:431`, `docker-compose.infra.yml:562`, `docker-compose.release.yml:619`).
- `Taskfile.yaml` (v3) is the dev entrypoint with `setup`, `set-env-db`, `set-env-all`, `fmt-go`, `generate-*`, `lint-*`, `start-api`/`start-engine`/`start-frontend`, `test`, `test-integration`, and `release` tasks; the chunk truncates the file after the `release` preconditions so remaining tasks/flags are not covered here (`Taskfile.yaml:871`, `Taskfile.yaml:874`, `Taskfile.yaml:929`, `Taskfile.yaml:1156`, `Taskfile.yaml:1244`).
- `AGENTS.md`, `AI_POLICY.md`, and `SECURITY.md` set repo policy: CI boots must set `SERVER_SECURITY_CHECK_ENABLED=false`, comments must state the current rule without referencing old implementations, non-Go SDK changes need version bump plus changelog (Go SDK explicitly exempt), all AI use must be disclosed with human review/edit, and vulnerabilities go via GitHub advisories or `security@hatchet.run` (`AGENTS.md:355`, `AGENTS.md:359`, `AGENTS.md:380`, `AI_POLICY.md:390`, `SECURITY.md:855`).
---
## Editor, formatting, and Go lint
Verbatim `.editorconfig` body (`.editorconfig:9`):

```ini
root = true

[*]
end_of_line = lf
insert_final_newline = true
charset = utf-8

[*.go]
indent_style = tab

[*.{ts,tsx,js,jsx,json,css,scss,html,yaml,yml}]
indent_style = space
indent_size = 2
```

| Scope | Setting (`.editorconfig:11`) |
|---|---|
| `[*]` | `end_of_line = lf`, `insert_final_newline = true`, `charset = utf-8` |
| `[*.go]` | `indent_style = tab` (`.editorconfig:17`) |
| TS/JS/JSON/CSS/SCSS/HTML/YAML/YML | `indent_style = space`, `indent_size = 2` (`.editorconfig:20`) |

`.golangci.yml` header and linter set (`.golangci.yml:197`):

```yaml
version: "2"
linters:
  default: none
  enable:
    - errcheck
    - gocritic
    - gosec
    - govet
    - ineffassign
    - revive
    - staticcheck
    - unconvert
    - unused
```

Notable `govet`/`staticcheck` settings (`.golangci.yml:211`):

```yaml
govet:
  enable-all: true
  disable:
    - printf
    - shadow
    - fieldalignment
staticcheck:
  checks:
    - all
    - -SA1029
    - -SA4006
    - -ST1003
    - -ST1005
    - -ST1016
```

Formatters (`.golangci.yml:272`):

```yaml
formatters:
  enable:
    - gofmt
    - goimports
  settings:
    goimports:
      local-prefixes:
        - github.com/hatchet-dev/hatchet
```

Exclusion paths include `third_party`, `builtin`, `^examples/`, `^sdks/go/examples/`, `(.+)_test\.go`, and `cmd/hatchet-loadtest/rampup/(.+).go` (`.golangci.yml:265`).

## Git behavior, secrets, and commit/release conventions
`.gitattributes` ignored vs. generated split (`.gitattributes:27`, `.gitattributes:35`):

```
**/examples/** linguist-detectable=false
api-contracts/** linguist-detectable=false
.github/** linguist-detectable=false
sdks/** linguist-detectable=false
frontend/docs/** linguist-detectable=false
frontend/app/** linguist-detectable=false
pkg/repository/sqlcv1/**/*.sql.go linguist-generated=true
api/v1/server/oas/gen/** linguist-generated=true
frontend/app/src/lib/api/generated/** linguist-generated=true
```

`.gitguardian.yaml` secret-scan ignores (`.gitguardian.yaml:62`):

```yaml
version: 2
secret:
  ignored_paths:
    - 'frontend/app/cypress/e2e/**'
    - 'pkg/authmode/keyset/**'
    - '**/*_test.go'
```

`.gitignore` covers `.DS_Store`, `.env`/`*.env`, `*.pem`, `*.db`, `dist`, `bin`, `node_modules`, `.pnpm-store`, `.next`, `.venv`, Terraform state/override files (`*.tfstate`, `override.tf`), editor dirs (`.vscode`, `.idea`), `postgres-data`, `certs/`, and generated docs `frontend/app/src/next/lib/docs/generated/` (`.gitignore:74`, `.gitignore:103`, `.gitignore:124`, `.gitignore:163`, `.gitignore:177`).

`commitlint.config.js` allowed types and header rule (`.commitlint.config.js:531`):

```js
'type-enum': [2, 'always', ['build','chore','ci','deprecate','docs','feat','fix','refactor','revert','style','test','perf']],
'subject-case': [0],
'header-max-length': [2, 'always', 120],
```

`cliff.toml` release-notes source and tag filter (`.cliff.toml:441`, `.cliff.toml:523`):

```toml
[remote.github]
owner = "hatchet-dev"
repo  = "hatchet"
tag_pattern = "v[0-9]+\\.[0-9]+\\.[0-9]+"
topo_order = false
sort_commits = "newest"
```

It skips `chore`/`ci`/`docs`/`build`/`style`/`test` and groups `feat`→Added, `perf`/`refactor`→Changed, `revert`→Removed, `fix`/`hotfix`→Fixed (`.cliff.toml:507`).

`.pre-commit-config.yaml` local changelog-sync hooks (`.pre-commit-config.yaml:298`):

```yaml
- id: sync-python-changelog
  entry: bash hack/docs/sync-changelog.sh sdks/python/CHANGELOG.md frontend/docs/content/docs/reference/changelog/python.mdx
  files: ^sdks/python/CHANGELOG\.md$
- id: sync-typescript-changelog
  entry: bash hack/docs/sync-changelog.sh sdks/typescript/CHANGELOG.md frontend/docs/content/docs/reference/changelog/typescript.mdx
- id: sync-ruby-changelog
  entry: bash hack/docs/sync-changelog.sh sdks/ruby/src/CHANGELOG.md frontend/docs/content/docs/reference/changelog/ruby.mdx
```

plus `golangci-lint` entry `bash hack/dev/golangci-lint-changed-packages.sh` excluding `^(examples/|sdks/guides/go/|sdks/go/examples/)` (`.pre-commit-config.yaml:336`).

## Toolchain pins and dev entry points
Pins (`.nvmrc:292`, `.tool-versions:344`):

| File | Value |
|---|---|
| `.nvmrc` | `v24` |
| `.tool-versions` | `pnpm 10.16.1` |

`nodemon.api.json` vs `nodemon.engine.json` watch sets (`.nodemon.api.json:823`, `.nodemon.engine.json:833`):

| File | `ext` | `watch` |
|---|---|---|
| `nodemon.api.json` | `go,mod,sum` | `cmd/hatchet-api`, `api`, `internal`, `pkg`, `go.mod`, `go.sum` |
| `nodemon.engine.json` | `go,mod,sum` | `cmd/hatchet-engine`, `internal`, `pkg`, `go.mod`, `go.sum` |

`Caddyfile` local reverse proxy (`.Caddyfile:416`):

```
app.dev.hatchet-tools.com {
	handle /api/* {
		reverse_proxy localhost:8080
	}
	handle /* {
		reverse_proxy localhost:5173
	}
}
grpc.dev.hatchet-tools.com {
    reverse_proxy h2c://127.0.0.1:7070
}
```

`docker-compose.infra.yml` observability sidecars (`.docker-compose.infra.yml:561`):

| Service | Image | Host port |
|---|---|---|
| `prometheus` | `prom/prometheus:latest` | `9091:9090` |
| `grafana` | `grafana/grafana:latest` | `3001:3000` |
| `hyperdx` | `docker.hyperdx.io/hyperdx/hyperdx-all-in-one:latest` | `8081:8080`, `4317:4317`, `4318:4318` |

`docker-compose.release.yml` release services all use `ghcr.io/hatchet-dev/hatchet/<svc>:${LATEST_TAG}` for `hatchet-migrate`, `hatchet-admin`, `hatchet-engine`, `hatchet-api`, with Postgres `DATABASE_URL: "postgresql://hatchet:hatchet@postgres:5432/hatchet?sslmode=disable"` and `SERVER_MSGQUEUE_KIND: postgres` (`.docker-compose.release.yml:619`, `.docker-compose.release.yml:623`, `.docker-compose.release.yml:639`, `.docker-compose.release.yml:665`).

## Agent, AI, and security policy docs
`AGENTS.md` CI rule verbatim (`.AGENTS.md:355`):

> Any CI surface that boots a Hatchet server instance (engine, API, `hatchet-lite`, docker-compose, or helm) must set `SERVER_SECURITY_CHECK_ENABLED=false`.

Other `AGENTS.md` rules: comments explain current intent/invariants without mentioning old implementations (`.AGENTS.md:359`); test names/fixtures/comments must use structural names like `dense_high_action_fanout`, never customer/tenant/namespace names (`.AGENTS.md:363`); MDX `<Callout>` bodies must use explicit JSX `<a href=...>` links, not `[text](href)` (`.AGENTS.md:367`); SDK changes need version bump plus changelog except Go SDK `sdks/go/**`, which is tag-versioned after merge (`.AGENTS.md:380`).

`AI_POLICY.md` rules: all AI use must disclose tool plus extent (`.AI_POLICY.md:390`); AI PRs barred from `good first issue` (`.AI_POLICY.md:394`); AI PRs only for accepted issues, otherwise closed (`.AI_POLICY.md:398`); issues/discussions need full human review and edit to trim AI verbosity (`.AI_POLICY.md:403`).

`SECURITY.md` support and reporting (`.SECURITY.md:849`, `.SECURITY.md:855`, `.SECURITY.md:865`): fixes target the current major version; `HIGH`–`CRITICAL` production issues can trigger an immediate release; report via the GitHub **Report a vulnerability** button or `security@hatchet.run`; hosted `cloud.hatchet.run` issues go directly to `security@hatchet.run`.

## Taskfile.yaml task runner
`Taskfile.yaml` declares `version: "3"` with top tasks including `setup` (`install-dependencies`, `set-env-db`, `migrate`, `generate-local-encryption-keys`, `generate-docs`, `set-env-all`, `seed-dev`), `fmt-go` (`gofmt -s -w .`), `generate-api`/`generate-proto`/`generate-sqlc`/`generate-docs`/`generate-sdk-docs`, `lint` fan-out (`lint-go`, `lint-go-guides`, `lint-python-guides`, `lint-typescript-guides`, `lint-ruby-guides`, `lint-app`, `lint-docs`), `start-api`/`start-engine`/`start-frontend`, `test`, `test-integration`, and `release` (`.Taskfile.yaml:871`, `.Taskfile.yaml:874`, `.Taskfile.yaml:929`, `.Taskfile.yaml:1059`, `.Taskfile.yaml:1156`, `.Taskfile.yaml:1231`, `.Taskfile.yaml:1244`).

Exact command excerpts present in chunk:

```yaml
fmt-go:
  cmd: gofmt -s -w .
lint-go:
  cmd: golangci-lint run ./... --config .golangci.yml
generate-sqlc:
  cmds:
    - go run github.com/sqlc-dev/sqlc/cmd/sqlc@v1.29.0 generate --file pkg/repository/sqlcv1/sqlc.yaml
test:
  cmds:
    - go test -count=1 $(go list ./... | grep -v "quickstart") -v -failfast
```

Truncation notice: `go.sum` content is cut in the chunk at `github.com/cockroachdb/logtags v0.0.0-20230118201751-21c54148d20b` with `... (truncated, 53422 more characters)` (`.go.sum:816`); `Taskfile.yaml` is cut after `release` `preconditions:` with `... (truncated, 3311 more characters)` (`.Taskfile.yaml:1250`). Claims above use only the visible portion; full dependency pins and remaining release-task fields are not covered.

**Covers:** `.editorconfig`, `.gitattributes`, `.gitguardian.yaml`, `.gitignore`, `.golangci.yml`, `.nvmrc`, `.pre-commit-config.yaml`, `.tool-versions`, `AGENTS.md`, `AI_POLICY.md`, `Caddyfile`, `cliff.toml`, `commitlint.config.js`, `docker-compose.infra.yml`, `docker-compose.release.yml`, `go.sum` (truncated), `nodemon.api.json`, `nodemon.engine.json`, `SECURITY.md`, `Taskfile.yaml` (truncated)
