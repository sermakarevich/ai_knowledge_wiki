[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Server config
**In one sentence:** The contributing component documents how to add a new Hatchet server configuration option end-to-end, from struct to env binding to docs.
## Key points
- Configuration changes must be reflected in the appropriate `pkg/config` package (contributing/developer-guides/updating-configuration.md:11).
- New config fields must be wired in `pkg/config/loader/loader.go` (contributing/developer-guides/updating-configuration.md:11).
- New fields use `mapstructure` tags for decoding, e.g. `RequestTimeout time.Duration \`mapstructure:"request_timeout"\`` (contributing/developer-guides/updating-configuration.md:13-16).
- To make config loadable via environment variables, the variable must be bound with a `BindEnv` call in `BindAllEnv()` (contributing/developer-guides/updating-configuration.md:18).
- Env binding follows the `v.BindEnv("request_timeout", "HATCHET_REQUEST_TIMEOUT")` pattern inside `BindAllEnv(v *viper.Viper)` (contributing/developer-guides/updating-configuration.md:20-22).
- Every new environment variable must be documented in `frontend/docs/pages/self-hosting/configuration-options.mdx` plus any other relevant documentation (contributing/developer-guides/updating-configuration.md:25).
---
## Updating configuration
The guide's full flow for `contributing/developer-guides/updating-configuration.md:9-30` is only 23 lines in a single source file, which is why it can read as site chrome on its own — but it is the load-bearing contract for every new Hatchet server option, and it touches three runtime surfaces:

1. Add the field to the appropriate struct in `pkg/config`, e.g.:
```go
type ServerConfig struct {
    RequestTimeout time.Duration `mapstructure:"request_timeout"`
}
```
2. Bind the environment variable in `BindAllEnv()` so it is loadable via env:
```go
func BindAllEnv(v *viper.Viper) {
    v.BindEnv("request_timeout", "HATCHET_REQUEST_TIMEOUT")
}
```
3. Document the variable in the self-hosting configuration reference:

| Variable | Description | Default Value |
| ------------------------- | ---------------------------- | ------------- |
| `HATCHET_REQUEST_TIMEOUT` | Duration of request timeouts | `5s` |

## Why this short guide matters
Skipping any of the three steps breaks a different consumer: the struct step breaks `mapstructure` decoding in `pkg/config`, the `BindEnv` step breaks env-based deploys (Docker, `hatchet-lite`, CI boots that rely on `SERVER_*` / `HATCHET_*` vars), and the docs step breaks the self-hosting configuration reference operators actually read. The summary calls this out explicitly as the required path for every new server option with `mapstructure` tags plus `BindAllEnv` in `pkg/config/loader/loader.go` and a docs entry (summary §8).

## Where the three touchpoints live
- Structs and decoding: `pkg/` shared libraries — see [02-pkg](02-pkg.md) — own the `pkg/config` packages; the guide names them as the first touchpoint.
- Runnables and env: `cmd/` entrypoints (`hatchet-api`, `hatchet-engine`, `hatchet-lite`, `hatchet-admin`) load config via `loader.NewConfigLoader` — see [06-cmd](06-cmd.md) — so an unbound var is silently unset at boot.
- Operator docs: the self-hosting reference under `frontend/docs/pages/self-hosting/configuration-options.mdx` — see [09-frontend](09-frontend.md) — is the discoverable surface; the guide requires updating it plus any other relevant page.
- Repo gates around the change: `Taskfile.yaml` orchestration and `task generate-all` + `git diff --exit-code` in CI, plus `AGENTS.md` / `AI_POLICY.md` contribution rules — see [16-top-level-files](16-top-level-files.md) and [12-github](12-github.md).

## How to verify a config change
1. Field present with `mapstructure` tag in the right `pkg/config` struct.
2. `BindEnv` entry present in `BindAllEnv()` in `pkg/config/loader/loader.go`.
3. Row present in the self-hosting configuration reference with variable, description, and default.
4. `task generate-all` clean (if codegen is affected) and the relevant `cmd/` binary boots with the new env var set.

**Covers:** `contributing/developer-guides/updating-configuration.md` (sole source file in `contributing/`, 23 lines) as the entry-point contract for `pkg/config` struct → `pkg/config/loader/loader.go:BindAllEnv` → `frontend/docs` self-hosting reference
