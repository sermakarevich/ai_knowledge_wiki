> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root defines editor style, VCS hygiene, lint/commit gates, version pins, dev routing, Docker services, and Taskfile orchestration for building, generating, testing, and releasing Hatchet.
## Key points
- `.editorconfig` enforces `lf` line endings, `utf-8` charset, final newline, tabs for Go and 2-space indent for TS/JS/JSON/CSS/HTML/YAML (`.editorconfig:1-14`).
- `.gitattributes` marks `examples/`, `api-contracts/`, `.github/`, `sdks/`, and frontend app/docs as `linguist-detectable=false` and marks sqlc, OpenAPI, docs snippets, SDK generated clients, and examples as `linguist-generated=true` (`.gitattributes:28-56`).
- `.golangci.yml` enables 9 linters (`errcheck`, `gocritic`, `gosec`, `govet`, `ineffassign`, `revive`, `staticcheck`, `unconvert`, `unused`) with `govet: enable-all: true` minus `printf`/`shadow`/`fieldalignment`, plus `gofmt`/`goimports` with `local-prefixes: github.com/hatchet-dev/hatchet` (`.golangci.yml:198-280`).
- `.pre-commit-config.yaml` syncs Python/TypeScript/Ruby changelogs via `hack/docs/sync-changelog.sh`, runs `pre-commit-hooks v6.0.0` hygiene checks, and runs `golangci-lint v2.12.2` via `hack/dev/golangci-lint-changed-packages.sh` (`.pre-commit-config.yaml:298-340`).
- `AGENTS.md` requires `SERVER_SECURITY_CHECK_ENABLED=false` on any CI boot of engine/API/`hatchet-lite`/docker-compose/helm, bans customer/tenant names in tests, and mandates SDK version-bump plus changelog except for Go SDK (`.AGENTS.md:355-380`).
- `AI_POLICY.md` requires disclosure of all AI assistance, bans AI PRs for `good first issue` and for non-accepted issues, and requires human review/editing of AI-assisted issues/discussions (`AI_POLICY.md:390-408`).
- `Taskfile.yaml` is the root task runner with `setup`, `generate-all`, `lint`, `test`, `test-integration`, `start-dev`, `release`, and codegen tasks for API (`hack/oas/`), proto (`hack/proto/proto.sh`), sqlc `v1.29.0`, docs, and SDK docs (`Taskfile.yaml:871-1252`).
- `docker-compose.release.yml` pins release images to `ghcr.io/hatchet-dev/hatchet/hatchet-{migrate,admin,engine,api}:${LATEST_TAG}` with Postgres `DATABASE_URL`, `SERVER_MSGQUEUE_KIND: postgres`, and shared `./generated:/hatchet/generated` config volume (`docker-compose.release.yml:618-688`).
---
## Editor and VCS hygiene
`.editorconfig` (14 lines) sets repository-wide formatting (`.editorconfig:9-21`):

```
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

`.gitattributes` (31 lines) controls GitHub linguist stats (`.gitattributes:28-56`):

| Pattern | Flag |
|---|---|
| `**/examples/**`, `api-contracts/**`, `.github/**`, `sdks/**`, `frontend/docs/**`, `frontend/app/**` | `linguist-detectable=false` |
| `pkg/repository/sqlcv1/**/*.sql.go` | `linguist-generated=true` (sqlc) |
| `api/v1/server/oas/gen/**`, `frontend/app/src/lib/api/generated/**` | `linguist-generated=true` (openapi) |
| `frontend/docs/snippets/**` | `linguist-generated=true` (docs) |
| `sdks/python/.../rest/api/**`, `sdks/python/.../rest/models/**`, `sdks/python/.../contracts/**`, `sdks/typescript/src/clients/rest/generated/**`, `sdks/typescript/src/protoc/**`, `pkg/client/rest/gen.go` | `linguist-generated=true` (sdks) |
| `examples/**` | `linguist-generated=true` (examples) |

`.gitignore` (119 lines) ignores secrets and local state including `.env`, `*.pem`, `*.crt`, `*.key`, `*.tfvars`, `*.tfstate`, `.terraform/`, `*kubeconfig*` (except `*kubeconfig*.go`), `postgres-data`, `certs/`, `*encryption-keys`, `node_modules`, `.next`, `.venv`, `bin`, `dist`, and generated docs at `frontend/app/src/next/lib/docs/generated/` and `frontend/docs/lib/generated/` (`.gitignore:74-192`).

`.gitguardian.yaml` (8 lines) configures secret scanning `version: 2` and ignores `frontend/app/cypress/e2e/**`, `pkg/authmode/keyset/**`, and `**/*_test.go` (` .gitguardian.yaml:62-69` cited as `.gitguardian.yaml:1-8` in source file).

## Go quality gates, commits, and dependencies
`.golangci.yml` (91 lines) selects linters and formatters (`.golangci.yml:197-287`):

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

| Setting | Value (`.golangci.yml:210-280`) |
|---|---|
| `govet.enable-all` | `true`, disabling `printf`, `shadow`, `fieldalignment` |
| `staticcheck.checks` | `all` minus `SA1029`, `SA4006`, `ST1003`, `ST1005`, `ST1016` |
| `formatters.enable` | `gofmt`, `goimports` |
| `goimports.local-prefixes` | `github.com/hatchet-dev/hatchet` |
| Excluded paths | `third_party`, `builtin`, `^examples/`, `^sdks/go/examples/`, `(.+)_test.go`, `cmd/hatchet-loadtest/rampup/` |

Exclusion rules suppress `SA1019` for legacy v0/v1 SDK migration paths (`pkg/v1`, `pkg/worker`, `pkg/client`, `sdks/go`, `cmd/hatchet-loadtest`, `cmd/hatchet-cli`, `internal/services/admin/v1`), plus targeted `cel.Declarations` and `msg.Retries` deprecations (`internal/cel/cel.go`, `internal/msgqueue/rabbitmq/rabbitmq.go`) (`.golangci.yml:252-263`).

`commitlint.config.js` (26 lines) extends `@commitlint/config-conventional`, restricts `type-enum` to `build`, `chore`, `ci`, `deprecate`, `docs`, `feat`, `fix`, `refactor`, `revert`, `style`, `test`, `perf`, disables `subject-case`, and caps `header-max-length` at `120` (`commitlint.config.js:531-554`).

`.pre-commit-config.yaml` (43 lines) defines three local changelog-sync hooks plus upstream hooks (`.pre-commit-config.yaml:298-340`):

| Hook `id` | `entry` / `rev` |
|---|---|
| `sync-python-changelog` | `bash hack/docs/sync-changelog.sh sdks/python/CHANGELOG.md frontend/docs/content/docs/reference/changelog/python.mdx` |
| `sync-typescript-changelog` | `bash hack/docs/sync-changelog.sh sdks/typescript/CHANGELOG.md frontend/docs/content/docs/reference/changelog/typescript.mdx` |
| `sync-ruby-changelog` | `bash hack/docs/sync-changelog.sh sdks/ruby/src/CHANGELOG.md frontend/docs/content/docs/reference/changelog/ruby.mdx` |
| `pre-commit-hooks rev: v6.0.0` | `check-merge-conflict`, `mixed-line-ending --fix=lf`, `end-of-file-fixer`, `trailing-whitespace`, `check-yaml` |
| `golangci-lint rev: v2.12.2` | `bash hack/dev/golangci-lint-changed-packages.sh`, excluding `examples/`, `sdks/guides/go/`, `sdks/go/examples/` |

`go.sum` (700 lines in source; content cut in chunk after `github.com/cockroachdb/logtags v0.0.0-20230118201751-21c54148d20b`) pins Go module hashes, e.g. `cel.dev/expr v0.25.2`, `connectrpc.com/connect v1.21.0`, `github.com/aws/aws-sdk-go-v2 v1.47.1` (chunk `go.sum:690-817`; file was truncated, remaining entries not visible).

## Runtime pins and file watchers
`.nvmrc` (2 lines) pins Node to `v24` (`.nvmrc:289-293`); `.tool-versions` (2 lines) pins `pnpm 10.16.1` (`.tool-versions:342-346`).

`nodemon.api.json` (7 lines) watches `cmd/hatchet-api`, `api`, `internal`, `pkg`, `go.mod`, `go.sum` for `go,mod,sum` extensions (chunk `nodemon.api.json:820-829`); `nodemon.engine.json` (7 lines) watches `cmd/hatchet-engine`, `internal`, `pkg`, `go.mod`, `go.sum` (chunk `nodemon.engine.json:831-839`). Both set `"restartable": "rs"` and `"verbose": true`.

## Agent instructions, AI policy, and security
`AGENTS.md` (31 lines) states contributor-agent rules (`.AGENTS.md:351-381`):

- CI boots of engine, API, `hatchet-lite`, docker-compose, or helm must set `SERVER_SECURITY_CHECK_ENABLED=false` because the check defaults enabled and phones home to `security.hatchet.run`.
- Comments must explain current intent/invariants, not old behavior.
- Tests must not contain customer/tenant/production namespace names; use structural names like `dense_high_action_fanout`.
- MDX `<Callout>` bodies must use explicit JSX `<a href="...">` links, not `[text](href)`, to avoid Prettier breaking MDX parsing.
- `sdks/**` changes need a version bump plus changelog entry, except Go SDK (`sdks/go/**`), which is versioned by post-merge git tags.

`AI_POLICY.md` (26 lines) adapts `pola-rs/polars/AI_POLICY.md`: all AI use must disclose tool plus extent; AI PRs are banned for `good first issue` and allowed only for accepted issues (undisclosed-but-suspected AI PRs are closed); AI-assisted issues/discussions require full human review and editing to trim verbosity/noise (`AI_POLICY.md:386-410`).

`SECURITY.md` (22 lines) supports only the current major version, prioritizes `HIGH`–`CRITICAL` production fixes (possibly immediate release), directs reports to the GitHub **Security → Report a vulnerability** advisory flow or `security@hatchet.run`, notes no bug bounty, and scopes policy to `hatchet-dev` open-source repos while routing `cloud.hatchet.run` concerns to `security@hatchet.run` (`SECURITY.md:844-866`).

## Dev routing and Docker services
`Caddyfile` (18 lines) defines local reverse proxies: `app.dev.hatchet-tools.com` with `tls internal`, `/api/* → localhost:8080` and `/* → localhost:5173`; `grpc.dev.hatchet-tools.com` with `tls internal` proxying `h2c://127.0.0.1:7070` (`Caddyfile:413-433`).

`docker-compose.infra.yml` (52 lines) provides observability infra (chunk `docker-compose.infra.yml:558-612`):

| Service | Image | Ports | Notes |
|---|---|---|---|
| `prometheus` (`hatchet-prometheus`) | `prom/prometheus:latest` | `9091:9090` | mounts `hack/dev/prometheus.yml`, `prometheus.web-config.yml`; `retention.time=200h`, `web.enable-lifecycle` |
| `grafana` (`hatchet-grafana`) | `grafana/grafana:latest` | `3001:3000` | `GF_SECURITY_ADMIN_USER/PASSWORD=admin`, `ALLOW_SIGN_UP=false`; mounts provisioning + dashboards; `depends_on: prometheus` |
| `hyperdx` (`hatchet-hyperdx`) | `docker.hyperdx.io/hyperdx/hyperdx-all-in-one:latest` | `8081:8080`, `4317:4317` (OTLP gRPC), `4318:4318` (OTLP HTTP) | shared `hatchet_hyperdx_data` volume |

`docker-compose.release.yml` (72 lines) runs the release stack from `${LATEST_TAG}` images with Postgres-backed queue (`SERVER_MSGQUEUE_KIND: postgres`), `SERVER_SECURITY_CHECK_ENABLED: false` on engine/API, `SERVER_OBSERVABILITY_ENABLED: true`, and `./generated:/hatchet/generated` mounts for admin/engine/api; engine exposes `7077:7077` and api exposes `8080:8080` (`docker-compose.release.yml:617-688`).

## Release-notes generation
`cliff.toml` (89 lines) configures `git-cliff` consolidated multi-tag changelogs for `hatchet-dev/hatchet` (requires `GITHUB_TOKEN`), with empty `header`/`body` and the merge loop in `footer` over `releases`, grouping core scopes `engine|api|migrate|admin|cli|dashboard|lite` or `engine`/`dashboard` PR labels into `Added` (`feat`), `Changed` (`perf`/`refactor`/breaking `!:`), `Removed` (`revert`), `Fixed` (`fix`/`hotfix`), skipping `skip changelog` labels and `chore|ci|docs|build|style|test` messages, filtered to `tag_pattern = "v[0-9]+\\.[0-9]+\\.[0-9]+"` sorted `newest` (`cliff.toml:437-526`).

## Taskfile orchestration
`Taskfile.yaml` (466 lines in source; chunk content cut after `release` preconditions) uses `version: "3"` with key tasks (chunk `Taskfile.yaml:868-1252`; file was truncated, tail not visible):

| Task | Command / effect |
|---|---|
| `setup` | `install-dependencies` → `set-env-db` → `migrate` → `generate-local-encryption-keys` → `generate-docs` → `set-env-all` → `seed-dev` |
| `set-env-db` / `set-env-all` | writes `.env` with local Postgres `5431`/`6431` URLs, encryption keyset paths, `SERVER_URL http://localhost:8080`, cookie secrets, `SERVER_MSGQUEUE_KIND=rabbitmq`, logger levels, gRPC `127.0.0.1:7070` |
| `fmt-go` / `fmt-app` / `fmt-docs` | `gofmt -s -w .`; `pnpm run prettier:fix/check` in `frontend/app`, `frontend/docs` |
| `generate-api(-server/-client)` | `bash ./hack/oas/generate-server.sh`, `bash ./hack/oas/generate-clients.sh` |
| `generate-proto` / `generate-proto-typescript-es` | `bash ./hack/proto/proto.sh`; `pnpm run generate-protoc-es` in `sdks/typescript` |
| `generate-sqlc` | `go run github.com/sqlc-dev/sqlc/cmd/sqlc@v1.29.0 generate --file pkg/repository/sqlcv1/sqlc.yaml` |
| `generate-docs` / `generate-sdk-docs-*` | `frontend/snippets/generate.py` plus changelog sync; per-SDK `docs/generate.sh` (python/typescript/ruby) and `go run ./docs/generator` (go) |
| `lint(-go/-app/-docs/...)` | `golangci-lint run ./... --config .golangci.yml`, plus guide linters (`ruff`, `pnpm lint:check`, `rubocop`) |
| `start-dev` / `start-api` / `start-engine` / `start-frontend` / `start-lite` | `goose-migrate` + `start-db` + api/engine/frontend via `hack/dev/start-*.sh` |
| `test` / `test-integration` | `go test -count=1 $(go list ./... \| grep -v "quickstart") -v -failfast`; integration adds `-tags integration` with `start-db`/`goose-migrate`/encryption keys and deferred `stop-db` |
| `release` | creates/pushes annotated tag triggering release pipeline (vars `CURRENT` from `git tag --points-at HEAD`, `TAG`) |

Truncated files: `go.sum` and `Taskfile.yaml` were cut in the chunk — claims above cover only the visible prefix; the remaining `go.sum` hashes and `Taskfile.yaml` tail (release preconditions onward) are not described.

**Covers:** `.editorconfig`, `.gitattributes`, `.gitguardian.yaml`, `.gitignore`, `.golangci.yml`, `.nvmrc`, `.pre-commit-config.yaml`, `.tool-versions`, `AGENTS.md`, `AI_POLICY.md`, `Caddyfile`, `cliff.toml`, `commitlint.config.js`, `docker-compose.infra.yml`, `docker-compose.release.yml`, `go.sum` (truncated), `nodemon.api.json`, `nodemon.engine.json`, `SECURITY.md`, `Taskfile.yaml` (truncated)
