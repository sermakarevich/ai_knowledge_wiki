[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .verdaccio
**In one sentence:** `.verdaccio` configures a local Verdaccio npm registry that stores packages under `tmp/local-registry` and proxies misses to npmjs while allowing unrestricted local publish.
## Key points
- Defines a single-file local registry at `.verdaccio/config.yml`, with storage rooted at `../tmp/local-registry/storage` (`.verdaccio/config.yml:2`).
- Declares one uplink named `npmjs` pointing at `https://registry.npmjs.org/` with `maxage: 60m` (`.verdaccio/config.yml:5-8`).
- Applies a catch-all `packages:` rule for `'**'` granting `access`, `publish`, and `unpublish` to `$all`, including non-authenticated users, because it is a local registry (`.verdaccio/config.yml:10-16`).
- Falls back to the `npmjs` uplink via `proxy: npmjs` when a package is not available locally (`.verdaccio/config.yml:18-19`).
- Sends logs to `stdout` in `pretty` format at `warn` level (`.verdaccio/config.yml:21-25`).
- Enables offline publishing with `publish: allow_offline: true` (`.verdaccio/config.yml:27-28`).
---
## Storage
Verbatim excerpt (`.verdaccio/config.yml:1-2`):
```yaml
# path to a directory with all packages
storage: ../tmp/local-registry/storage
```

| Parameter | Value | File:line |
|---|---|---|
| `storage` | `../tmp/local-registry/storage` | `.verdaccio/config.yml:2` |

## Uplinks
Verbatim excerpt (`.verdaccio/config.yml:4-8`):
```yaml
# a list of other known repositories we can talk to
uplinks:
  npmjs:
    url: https://registry.npmjs.org/
    maxage: 60m
```

| Parameter | Value | File:line |
|---|---|---|
| `uplinks.npmJs` | `npmjs` | `.verdaccio/config.yml:6` |
| `uplinks.npmJs.url` | `https://registry.npmjs.org/` | `.verdaccio/config.yml:7` |
| `uplinks.npmJs.maxage` | `60m` | `.verdaccio/config.yml:8` |

## Packages
Verbatim excerpt (`.verdaccio/config.yml:10-19`):
```yaml
packages:
  '**':
    # give all users (including non-authenticated users) full access
    # because it is a local registry
    access: $all
    publish: $all
    unpublish: $all

    # if package is not available locally, proxy requests to npm registry
    proxy: npmjs
```

| Parameter | Value | File:line |
|---|---|---|
| `packages.'**'.access` | `$all` | `.verdaccio/config.yml:14` |
| `packages.'**'.publish` | `$all` | `.verdaccio/config.yml:15` |
| `packages.'**'.unpublish` | `$all` | `.verdaccio/config.yml:16` |
| `packages.'**'.proxy` | `npmjs` | `.verdaccio/config.yml:19` |

## Logs
Verbatim excerpt (`.verdaccio/config.yml:21-25`):
```yaml
# log settings
logs:
  type: stdout
  format: pretty
  level: warn
```

| Parameter | Value | File:line |
|---|---|---|
| `logs.type` | `stdout` | `.verdaccio/config.yml:23` |
| `logs.format` | `pretty` | `.verdaccio/config.yml:24` |
| `logs.level` | `warn` | `.verdaccio/config.yml:25` |

## Publish
Verbatim excerpt (`.verdaccio/config.yml:27-28`):
```yaml
publish:
  allow_offline: true # set offline to true to allow publish offline
```

| Parameter | Value | File:line |
|---|---|---|
| `publish.allow_offline` | `true` | `.verdaccio/config.yml:28` |

**Covers:** `.verdaccio/config.yml`
