---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: inngest/inngest

### Q1. What is Inngest's durable-functions model and what is the standard developer workflow?
> [!tip]- Answer
> Inngest is a durable-functions platform that replaces queues, state management, and scheduling so developers write reliable step functions without touching infrastructure.
> The standard workflow is to write functions with language SDKs, run the Dev Server locally at `http://localhost:8288`, deploy to your own infrastructure, sync via the Platform or self-hosted server, and receive HTTPS invocations on triggering events. See [[wiki/01-overview|Overview]].

### Q2. What does the `.devcontainer` setup provide for developing inngest/inngest?
> [!tip]- Answer
> It provides a reproducible two-file VS Code Dev Container for Go development of `inngest/inngest` based on `mcr.microsoft.com/vscode/devcontainers/go` with Go 1.18/1-bullseye variants.
> The Dockerfile installs `curl`, `build-essential`, Goreleaser, `cue`, and golangci-lint v2.1.2, while `devcontainer.json` sets Go tooling defaults, five extensions, and `remoteUser: vscode`. See [[wiki/02-devcontainer|.devcontainer]].

### Q3. How does `.github/` automate contributions, CI, and releases?
> [!tip]- Answer
> `.github/` holds 25 source files: bug and feature issue templates, a PR template requiring Description plus Release and Migration notes, Copilot instructions pinning Go 1.24+ and pnpm 10.18.2, and 21 Actions workflows.
> CI splits by path with `go.yaml` for Go lint and `-race` tests versus `ui/**`-only frontend workflows, `e2e.yml` runs TS/Go/batch suites against a locally built dev server, and a release-pr/tag/release/prerelease pipeline ships via GoReleaser, npm, and Vercel. See [[wiki/03-github|.github]].

### Q4. What commands does `cmd/` expose and how do `dev` and `start` differ?
> [!tip]- Answer
> `cmd/` bootstraps the `inngest` binary over `urfave/cli/v3`, forcing UTC and exposing `dev`, `start`, `api`, `login/logout/auth`, `debug`, `conformance`, `doctor`, and `version` with global `--json`, `--verbose`, and `--log-level` flags.
> `inngest dev` runs the local Dev Server while `inngest start` runs the server with external persistence requiring `--signing-key` and `--event-key`, complemented by auto-generated `api` v2 subcommands and OAuth device login. See [[wiki/04-cmd|Cmd]].

### Q5. What knowledge and runbooks does `docs/` contain for contributors and operators?
> [!tip]- Answer
> `docs/` is the contributor and operator knowledge layer with `CONTRIBUTING.md`, `DEVSERVER_ARCHITECTURE.md`, the schema-first REST API v2 authoring flow, `OPENAPI_WORKFLOW.md`, `POSTGRES_RETENTION.md`, `defer.md`, and the Fumadocs API-docs site plus design plans.
> Key rules are status-gated Postgres deletion with a 30-day default because debounce, `waitForEvent`, and retries outlive simple age cutoffs, and deferred runs capped at 20 per run and 4 MB input via `OpcodeDeferAdd`/`Abort`. See [[wiki/05-docs|Docs]].

### Q6. What does the `internal/embeddocs` package do?
> [!tip]- Answer
> It is the embedded documentation filesystem, a single 15-line Go package `embeddocs` in `internal/embeddocs/docs.go`.
> It uses `//go:embed website/pages/docs/*` into an `embed.FS` variable `EmbeddedDocs` and exposes `GetDocsFS()` returning `fs.Sub(EmbeddedDocs, "website/pages/docs")`. See [[wiki/06-internal|Internal]].

### Q7. How is the Inngest CLI distributed via `npm/`?
> [!tip]- Answer
> `npm/` packages the Go-built CLI binary as the `inngest-cli` npm distribution with `bin` entries `inngest` and `inngest-cli` pointing at `bin/inngest`.
> The `postinstall.ts` script downloads the platform artifact from the CDN first with GitHub Releases fallback, supporting only linux/darwin `.tar.gz` and win32 `.zip` on arm64/amd64, with `SKIP_POSTINSTALL` to bypass the download. See [[wiki/07-npm|npm]].

### Q8. What core runtime does `pkg/` implement?
> [!tip]- Answer
> `pkg/` is the core Go monorepo holding event ingest over `POST /e/{key}` and `POST /invoke/{slug}`, the `Executor` and `Opcode` durable-execution domain, Redis-backed queue/state with constraint APIs, and management APIs in `apiv1`/`v2`.
> It also holds the connect gateway with 10/100 apps-per-connection limits, `Service` lifecycle, CQRS over Postgres/SQLite, shared headers and size/time/retry constants. See [[wiki/08-pkg|pkg]].

### Q9. What service contracts does `proto/` define as source of truth?
> [!tip]- Answer
> `proto/` is the single source of truth for protobuf/gRPC contracts covering public REST API v2, the SDK connect gateway envelope, queue producer/consumer, durable run state, capacity constraints, and debug inspection.
> Codegen is pinned per package by `buf.gen.yaml` files and the generated Go stubs, gateway, Connect, and OpenAPI artifacts are checked in under `proto/gen/`. See [[wiki/09-proto|Proto]].

### Q10. What helper tasks do `scripts/` automate?
> [!tip]- Answer
> `scripts/` provides bash helpers that validate `docs/plans` status and checklists, wrap `go run ./tools/release-notes` for build/collect/pr-body/prerelease commands, refresh the LiteLLM price snapshot, and gate CI on HTTP health.
> The plan checker enforces `Draft`/`Active`/`Paused`/`Done`/`Cancelled` status consistency, the price script slims into `model_prices.json`, and `wait-for-healthy.sh` polls `curl -fsS` up to a timeout. See [[wiki/10-scripts|scripts]].

### Q11. How does `tests/` verify Inngest end to end?
> [!tip]- Answer
> `tests/` drives a live dev server at `http://127.0.0.1:8288` through Go SDK harnesses, a shared GraphQL/REST client with `WaitForRunStatus` and `WaitForRunTraces`, executor unit tests, and JS fixtures.
> It pins API v2 invoke/idempotency semantics, CEL run-filtering with `422 expression_invalid`, signing-key auth `401`s, and batching with `MaxSize`/`Timeout` configs. See [[wiki/11-tests|Tests]].

### Q12. What standalone CLIs live in `tools/`?
> [!tip]- Answer
> `tools/` holds `convert-openapi` for OpenAPI v2-to-v3 docs conversion, `model-prices` for slimming LiteLLM pricing, `protoc-gen-inngest-includes` for include-selector codegen, `release-notes` for changelog and PR-body assembly, and `schema-dump` for SQLite/Postgres schema regeneration.
> Each is a focused operator CLI, for example stripping internal paths and injecting hand-authored examples during docs conversion and migrating a scratch DB via goose before dumping. See [[wiki/12-tools|Tools]].

### Q13. How is the `ui/` frontend monorepo organized?
> [!tip]- Answer
> `ui/` is a pnpm/Turborepo monorepo of TypeScript plus Tailwind frontends with `apps/dashboard` for Cloud, `apps/dev-server-ui` for local development, `apps/support`, and `packages/components` shared UI, all communicating over GraphQL.
> The Cloud dashboard is a TanStack Start app on Vercel using urql with auth/retry exchanges, `useSkippableGraphQLQuery` states, safe-CTA URL checks, and sandbox secret management with a capped `.env` parser. See [[wiki/13-ui|UI]].

### Q14. What is `vendor/` and why should it not be treated as first-party code?
> [!tip]- Answer
> `vendor/` is a checked-in copy of every Go module dependency totaling 9938 files pinned by `vendor/modules.txt`, provided for reference only.
> The largest groups are `github.com`, `modernc.org` for pure-Go SQLite, `golang.org`, OpenTelemetry, and gRPC, with many large generated files truncated rather than fully summarized. See [[wiki/14-vendor|Vendor]].

### Q15. What contracts do the repository root files define for building and releasing?
> [!tip]- Answer
> The root defines build, lint, release, codegen, and contribution contracts via Nix flake dev shell, GoReleaser static binaries and Docker multi-arch images, golangci-lint v2 with `modernize`, git-cliff Conventional Commits, and pinned buf/sqlc/tygo codegen.
> It also defines the Inngest function config in `schema.json` requiring `id`, `name`, and `triggers`, plus `install.sh` SHA-256-verified CLI installs. See [[wiki/15-top-level-files|Top-level-files]].

### Q16. Should a team building long-running event-driven workflows adopt Inngest's self-hosted stack over bare queues and cron?
> [!tip]- Answer
> Yes for teams that want durable steps with retries, debounce, `waitForEvent`, flow control, and local-to-production parity via `dev`/`start`, SDKs, and observable UIs without operating queue and scheduler infrastructure.
> Adopt it only if the team accepts Go plus TypeScript/Python/Go/Kotlin SDKs, Postgres retention operations with status-gated deletion, protobuf-driven API evolution, and Cloud sandbox limits such as paid plans and default VPC. See [[wiki/01-overview|Overview]].
