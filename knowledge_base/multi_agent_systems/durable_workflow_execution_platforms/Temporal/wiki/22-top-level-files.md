> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Top-Level Files
**In one sentence:** The repository root files define the Docker build context, Git behavior, GoReleaser release builds, agent development workflow, and pinned Go dependency set for the Temporal server.
## Key points
- `.dockerignore` excludes VCS, IDE, docs, and built binaries (`tdbg`, `temporal-server`, `temporal-cassandra-tool`, `temporal-sql-tool`, `temporal-elasticsearch-tool`) from the Docker build context (`.dockerignore:1-18`).
- `.gitattributes` routes `*.png` and `*.jpg` through Git LFS with `filter=lfs diff=lfs merge=lfs -text` (`.gitattributes:1-2`).
- `.gitignore` ignores local build/test artifacts (`.tmp/`, `.bin/`, `*.out`, `*.test`, `*.xml`, `*.cov`), built executables (`/temporal-*`, `/tctl*`, `/tdbg`, `/fairsim`), proto images (`/proto/image.bin`, `/proto/chasm.bin`, `/proto/api.binpb`), `/dist`, and `.agents/` (`.gitignore:1-50`).
- `.gitmodules` declares one submodule, `develop/docker-compose/grafana/provisioning/temporalio-dashboards`, sourced from `https://github.com/temporalio/dashboards` (`.gitmodules:1-4`).
- `.goreleaser.yml` (GoReleaser v2) builds five binaries — `temporal-server`, `temporal-cassandra-tool`, `temporal-sql-tool`, `temporal-elasticsearch-tool`, `tdbg` — with `CGO_ENABLED=0` for `linux`/`darwin`/`windows` on `amd64`/`arm64`, bundling `./config/*` and writing `sha256` `checksums.txt` (`.goreleaser.yml:1-202`).
- `AGENTS.md` defines the contributor workflow: review code guidelines, respect the `/api`, `/chasm`, `/client`, `/cmd`, `/common`, `/components`, `/config`, `/proto`, `/schema`, `/service` layout, and use `make lint-code-fast`, `make proto`, and `-tags test_dep` test runs (`AGENTS.md:1-43`).
- `go.sum` pins the full transitive Go module dependency set (e.g. `cel.dev/expr v0.25.2`, `cloud.google.com/go v0.123.0`, `github.com/aws/aws-sdk-go-v2 v1.43.4`); the chunk excerpt was truncated after ~371 lines so the remaining entries were not examined (`go.sum:1-371`).
---
## Docker and Git plumbing
Verbatim excerpts:

`.dockerignore` (18 lines):
```text
.coverage
.testoutput
.github
.idea
.vscode
*.md
develop/docker-compose
.git
# exclude binaries from the docker build context
tdbg
temporal-server
temporal-cassandra-tool
temporal-sql-tool
temporal-elasticsearch-tool
```

`.gitattributes` (3 lines):
```text
*.png filter=lfs diff=lfs merge=lfs -text
*.jpg filter=lfs diff=lfs merge=lfs -text
```

`.gitignore` notable entries (exact names):

| Pattern | Purpose |
|---|---|
| `.tmp/`, `.bin/`, `.stamp/` | Local build scratch dirs (`.gitignore:1-3`) |
| `.idea/`, `.vscode`, `*.code-workspace`, `.DS_Store` | IDE/OS files (`.gitignore:5-9`) |
| `*.out`, `*.test`, `*.xml`, `*.swp`, `*.cov`, `*.html`, `/test.log` | Test/coverage/editor artifacts; `!tools/testrunner/testdata/*.xml` re-includes test fixtures (`.gitignore:12-19`) |
| `/temporal-*`, `/tctl*`, `/tdbg`, `/fairsim` | Executables produced by the repo (`.gitignore:21-25`) |
| `/proto/image.bin`, `/proto/chasm.bin`, `/proto/api.binpb` | Proto images and API+Google proto dependencies (`.gitignore:27-31`) |
| `/dist` | Goreleaser output (`.gitignore:33-34`) |
| `.spr.yml` | Git SPR config (`.gitignore:39-40`) |
| `.agents/` | AI agent files (`.gitignore:47-48`) |

`.gitmodules` (exact entry):
```ini
[submodule "develop/docker-compose/grafana/provisioning/temporalio-dashboards"]
	path = develop/docker-compose/grafana/provisioning/temporalio-dashboards
	url = https://github.com/temporalio/dashboards
```

## Release builds (`.goreleaser.yml`)
GoReleaser v2 configuration (`.goreleaser.yml:1-2`):

- `before.hooks`: `go mod download` (`.goreleaser.yml:4-6`).
- `snapshot.version_template`: `"{{ .Version }}-SNAPSHOT-{{ .ShortCommit }}"` (`.goreleaser.yml:8-9`).
- `archives` id `default` covers ids `temporal-server`, `temporal-cassandra-tool`, `temporal-sql-tool`, `temporal-elasticsearch-tool`, `tdbg`, with `name_template: "{{ .ProjectName }}_{{ .Version }}_{{ .Os }}_{{ .Arch }}"`, `zip` format override on `windows`, and bundled `files: ./config/*` (`.goreleaser.yml:11-24`).
- `builds` table (exact `id` / `dir` / `binary`):

| id | dir | binary |
|---|---|---|
| `temporal-server` | `cmd/server` | `temporal-server` (`.goreleaser.yml:27-29`) |
| `temporal-cassandra-tool` | `cmd/tools/cassandra` | `temporal-cassandra-tool` (`.goreleaser.yml:44-46`) |
| `temporal-sql-tool` | `cmd/tools/sql` | `temporal-sql-tool` (`.goreleaser.yml:56-58`) |
| `temporal-elasticsearch-tool` | `cmd/tools/elasticsearch` | `temporal-elasticsearch-tool` (`.goreleaser.yml:68-70`) |
| `tdbg` | `cmd/tools/tdbg` | `tdbg` (`.goreleaser.yml:80-82`) |

- Every build sets `env: CGO_ENABLED=0` and targets `goos: [linux, darwin, windows]` × `goarch: [amd64, arm64]` (`.goreleaser.yml:30-43`, `.goreleaser.yml:47-55`, `.goreleaser.yml:59-67`, `.goreleaser.yml:71-79`, `.goreleaser.yml:83-91`).
- Only `temporal-server` carries `tags: [disable_grpc_modules]`, with the comment that the tag excludes gRPC dependencies from `cloud.google.com/go/storage` to reduce binary size since only the REST client (`storage.NewClient`), not `storage.NewGRPCClient`, is used (`.goreleaser.yml:32-36`).
- `checksum.name_template: "checksums.txt"`, `algorithm: sha256` (`.goreleaser.yml:193-195`); `changelog.disable: true` (`.goreleaser.yml:197-198`); `announce.skip: true` (`.goreleaser.yml:200-201`).

## Agent workflow (`AGENTS.md`)
`AGENTS.md` requires reviewing it and `.github/copilot-instructions.md` before any implementation or review (`AGENTS.md:1-9`). Declared project structure (verbatim paths):

- `/api`: proto definitions and generated code; `/chasm`: Chasm library; `/client`: inter-service client libraries; `/cmd`: CLI commands and mains; `/common`, `/common/dynamicconfig`, `/common/membership`, `/common/metrics`, `/common/namespace`, `/common/nexus`, `/common/persistence`; `/components`: nexus components; `/config`; `/docs`; `/proto`; `/schema`; `/service` including `/service/frontend`, `/service/history`, `/service/matching`, `/service/worker` (`AGENTS.md:11-33`).

Development commands (exact):

| Command | Scope |
|---|---|
| `make lint-code-fast` | Fast Go linting, changed packages (`AGENTS.md:37`) |
| `make lint-code` | Full Go linting, all packages (`AGENTS.md:38`) |
| `make fmt-imports` | Formatting imports (`AGENTS.md:39`) |
| `make proto` | Code generation (`AGENTS.md:40`) |
| `make update-go-api` | Update API proto (`AGENTS.md:41`) |

Test rule: always include `-tags test_dep`; include the `integration` tag only for integration tests (`AGENTS.md:42`). Workflow: inspect surrounding code/tests/config, implement with existing patterns and regenerate on `.proto` or `//go:generate` changes, then run relevant tests plus `make lint-code-fast` (`AGENTS.md:44-49`).

## Dependency pins (`go.sum`)
`go.sum` (711 lines) records `h1:` content hashes plus `/go.mod` hashes for every transitive Go dependency (`go.sum:1-711`). Visible head of the file includes `cel.dev/expr v0.25.2`, `cloud.google.com/go v0.123.0` (+ `auth`, `compute/metadata`, `iam`, `logging`, `monitoring`, `storage v1.62.1`), `dario.cat/mergo v1.0.2`, `github.com/aws/aws-sdk-go-v2 v1.43.4` (+ `config`, `credentials`, `service/s3`, `service/sts`, `service/lambda`), `github.com/aws/smithy-go v1.27.6`, `github.com/benbjohnson/clock v1.3.5`, and `github.com/cactus/go-statsd-client/v5 v5.1.0` (`go.sum:1-50`). The chunk excerpt was truncated at `github.` mid-line (~line 372, "55329 more characters" remaining), so entries beyond that point were not examined.

**Covers:** `.dockerignore`, `.gitattributes`, `.gitignore`, `.gitmodules`, `.goreleaser.yml`, `AGENTS.md`, `go.sum` (truncated in chunk; tail not examined)
