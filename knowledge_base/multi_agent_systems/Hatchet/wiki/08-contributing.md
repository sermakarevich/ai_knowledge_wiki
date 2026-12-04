> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# contributing
**In one sentence:** The `contributing` developer guide prescribes a three-step workflow for adding a new Hatchet server configuration value — typed struct field, `BindAllEnv` binding, and docs-table entry (contributing/developer-guides/updating-configuration.md:1-3).
## Key points
- New server configuration is a three-step workflow: add the typed struct field with a `mapstructure` tag in the appropriate `pkg/config` package and wire it in `pkg/config/loader/loader.go`; add the matching `BindEnv` call in `BindAllEnv()` so the key loads from its env var; document the variable in a `Variable | Description | Default Value` table in the self-hosting configuration docs (contributing/developer-guides/updating-configuration.md:3, contributing/developer-guides/updating-configuration.md:10-14, contributing/developer-guides/updating-configuration.md:17-21).
- The config-doc example names struct field `RequestTimeout` with key `request_timeout`, env var `HATCHET_REQUEST_TIMEOUT` bound via `BindAllEnv(v *viper.Viper)`, documented with description `Duration of request timeouts` and default `5s` (contributing/developer-guides/updating-configuration.md:5-7, contributing/developer-guides/updating-configuration.md:12-14, contributing/developer-guides/updating-configuration.md:19-21).
- All three layers ship together in one change — the `pkg/config` struct field, the loader binding, and the docs-table row — so a new setting is loadable from its environment variable and documented at the same time (contributing/developer-guides/updating-configuration.md:3-21).
---
## The three-step workflow
Modifications to Hatchet's configuration belong in the appropriate [`pkg/config`](../pkg/config) package and are wired in [`pkg/config/loader/loader.go`](../../pkg/config/loader/loader.go) (contributing/developer-guides/updating-configuration.md:3).

1. Add the field to the appropriate struct in `pkg/config`:

```go
type ServerConfig struct {
    RequestTimeout time.Duration `mapstructure:"request_timeout"`
}
```

2. Bind the key to its environment variable in `BindAllEnv()` in `pkg/config/loader/loader.go`:

```go
func BindAllEnv(v *viper.Viper) {
    v.BindEnv("request_timeout", "HATCHET_REQUEST_TIMEOUT")
}
```

3. Document the variable in `frontend/docs/pages/self-hosting/configuration-options.mdx`:

| Variable | Description | Default Value |
| ------------------------- | ---------------------------- | ------------- |
| `HATCHET_REQUEST_TIMEOUT` | Duration of request timeouts | `5s` |

## Exact names in the worked example
Exact parameter names in the example: struct field `RequestTimeout` (`contributing/developer-guides/updating-configuration.md:6`), config key `request_timeout` (`contributing/developer-guides/updating-configuration.md:6`), env var `HATCHET_REQUEST_TIMEOUT` (`contributing/developer-guides/updating-configuration.md:13`), function `BindAllEnv(v *viper.Viper)` (`contributing/developer-guides/updating-configuration.md:12`), doc file `frontend/docs/pages/self-hosting/configuration-options.mdx` (`contributing/developer-guides/updating-configuration.md:17`).

**Covers:** `contributing/developer-guides/updating-configuration.md` (server config workflow: `pkg/config` struct field, `BindAllEnv` binding, self-hosting docs-table entry)
