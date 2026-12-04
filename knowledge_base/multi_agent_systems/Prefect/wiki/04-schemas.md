[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Schemas
**In one sentence:** The `schemas` component defines JSON-Schema contracts that validate `prefect.yaml` deployment files and Prefect settings, including deployment, schedule, concurrency, API, CLI, and client options.
## Key points
- `schemas/prefect.yaml.schema.json` defines a `ConcurrencyLimitSpec` object with `limit`, `collision_strategy`, and `grace_period_seconds` fields (schemas/prefect.yaml.schema.json:11-52).
- `schemas/prefect.yaml.schema.json` defines a `CronSchedule` object requiring `cron` and accepting `timezone` and `day_or` (default `true`) (schemas/prefect.yaml.schema.json:53-91).
- `schemas/prefect.yaml.schema.json` defines `DeploymentConfig` with `name`, `version`, `version_type`, `tags`, `description`, `schedule`/`schedules`, `paused`, `flow_name`, and `entrypoint` (schemas/prefect.yaml.schema.json:92-281).
- `DeploymentConfig.schedule` (and each entry of `schedules`) accepts `RawScheduleConfig`, `DeploymentScheduleCreate`, `IntervalSchedule`, `CronSchedule`, `RRuleSchedule`, `NoSchedule`, or null (schemas/prefect.yaml.schema.json:158-230).
- `DeploymentConfig.concurrency_limit` accepts an integer, a `ConcurrencyLimitSpec`, or null, and the config also carries `parameters`, `enforce_parameter_schema`, `build`, and `push` (schemas/prefect.yaml.schema.json:243-329).
- `schemas/settings.schema.json` defines `APISettings` with `url`, `auth_string`, `key`, `tls_insecure_skip_verify` (default `false`), `ssl_cert_file`, `enable_http2` (default `false`), and `request_timeout` (default `60.0`) (schemas/settings.schema.json:338-438).
- `schemas/settings.schema.json` defines `CLISettings` (`colors` default `true`, `prompt`, `wrap_lines` default `true`), `ClientMetricsSettings` (`enabled` default `false`, `port` default `4201`), and `ClientSettings` (`max_retries` default `5`, `retry_jitter_factor` default `0.2`, `retry_extra_codes`, `csrf_support_enabled` default `true`, `custom_headers`) (schemas/settings.schema.json:440-595).
---
## prefect.yaml.schema.json
Validates `prefect.yaml`; visible `$defs` are `ConcurrencyLimitSpec`, `CronSchedule`, and (partially) `DeploymentConfig`:

```json
"ConcurrencyLimitSpec": {
    "properties": {
        "limit": { "anyOf": [{ "type": "integer" }, { "type": "null" }], "default": null },
        "collision_strategy": { "anyOf": [{ "type": "string" }, { "type": "null" }], "default": null },
        "grace_period_seconds": { "anyOf": [{ "type": "integer" }, { "type": "null" }], "default": null }
    },
    "title": "ConcurrencyLimitSpec",
    "type": "object"
}
```
(schemas/prefect.yaml.schema.json:11-52).

```json
"CronSchedule": {
    "properties": {
        "cron": { "examples": ["0 0 * * *"], "type": "string" },
        "timezone": { "anyOf": [{ "type": "string" }, { "type": "null" }], "default": null, "examples": ["America/New_York"] },
        "day_or": { "default": true, "type": "boolean" }
    },
    "required": ["cron"]
}
```
(schemas/prefect.yaml.schema.json:53-91).

| `DeploymentConfig` field | Type (per schema) |
|---|---|
| `name` / `version` / `version_type` / `description` | string or null (schemas/prefect.yaml.schema.json:94-157) |
| `tags` | string, array, or null (schemas/prefect.yaml.schema.json:130-145) |
| `schedule` | one of 6 schedule `$ref`s, null-object, or null (schemas/prefect.yaml.schema.json:158-190) |
| `schedules` | array of the same schedule variants, or null (schemas/prefect.yaml.schema.json:191-230) |
| `paused` | boolean or null (schemas/prefect.yaml.schema.json:231-242) |
| `concurrency_limit` | integer, `ConcurrencyLimitSpec`, or null (schemas/prefect.yaml.schema.json:243-257) |
| `flow_name` / `entrypoint` | string or null (schemas/prefect.yaml.schema.json:258-281) |
| `parameters` | object with additional properties allowed (schemas/prefect.yaml.schema.json:282-286) |
| `enforce_parameter_schema` | boolean or null (schemas/prefect.yaml.schema.json:287-298) |
| `build` / `push` | array of objects, object, or null (schemas/prefect.yaml.schema.json:299-329) |

File was truncated in the chunk at `push` (schemas/prefect.yaml.schema.json:329); remaining ~963-line file contents beyond that point were not visible, so no claims are made about them.

## settings.schema.json
Validates settings groups; each leaf documents `supported_environment_variables`:

| Setting | Key fields, defaults, env vars |
|---|---|
| `APISettings` | `url` (`PREFECT_API_URL`), `auth_string` (`PREFECT_API_AUTH_STRING`, `writeOnly`, `format: password`), `key` (`PREFECT_API_KEY`, `writeOnly`, `format: password`), `tls_insecure_skip_verify` default `false` (`PREFECT_API_TLS_INSECURE_SKIP_VERIFY`), `ssl_cert_file` (`PREFECT_API_SSL_CERT_FILE`), `enable_http2` default `false` (`PREFECT_API_ENABLE_HTTP2`), `request_timeout` default `60.0` (`PREFECT_API_REQUEST_TIMEOUT`) (schemas/settings.schema.json:338-438) |
| `CLISettings` | `colors` default `true` (`PREFECT_CLI_COLORS`), `prompt` default `null` (`PREFECT_CLI_PROMPT`), `wrap_lines` default `true` (`PREFECT_CLI_WRAP_LINES`) (schemas/settings.schema.json:440-480) |
| `ClientMetricsSettings` | `enabled` default `false` (`PREFECT_CLIENT_METRICS_ENABLED`, `PREFECT_CLIENT_ENABLE_METRICS`), `port` default `4201` (`PREFECT_CLIENT_METRICS_PORT`) (schemas/settings.schema.json:481-506) |
| `ClientSettings` (partial) | `max_retries` default `5`, minimum `0` (`PREFECT_CLIENT_MAX_RETRIES`); `retry_jitter_factor` default `0.2` (`PREFECT_CLIENT_RETRY_JITTER_FACTOR`); `retry_extra_codes` e.g. `"404,429,503"` (`PREFECT_CLIENT_RETRY_EXTRA_CODES`); `csrf_support_enabled` default `true` (`PREFECT_CLIENT_CSRF_SUPPORT_ENABLED`); `custom_headers` object e.g. `{"X-Custom-Header": "value"}` (`PREFECT_CLIENT_CUSTOM_HEADERS`) (schemas/settings.schema.json:507-595) |

Verbatim excerpt:
```json
"request_timeout": {
    "default": 60.0,
    "description": "The default timeout for requests to the API",
    "supported_environment_variables": ["PREFECT_API_REQUEST_TIMEOUT"],
    "title": "Request Timeout",
    "type": "number"
}
```
(schemas/settings.schema.json:427-435).

File was truncated in the chunk at `server_version_check_en` (schemas/settings.schema.json:596); remaining ~3248-line file contents beyond that point were not visible, so no claims are made about them.

**Covers:** schemas/prefect.yaml.schema.json, schemas/settings.schema.json
