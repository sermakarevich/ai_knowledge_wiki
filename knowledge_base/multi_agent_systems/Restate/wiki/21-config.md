[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .config
**In one sentence:** The `.config/` directory holds tooling defaults for `cargo hakari` dependency unification and `cargo nextest` test timeouts.
## Key points
- `.config/` contains exactly two tooling configuration files, `hakari.toml` and `nextest.toml`, and no service or runtime code (`.config/hakari.toml:1`, `.config/nextest.toml:1`).
- `hakari.toml` designates `restate-workspace-hack` as the `hakari-package` that centralizes unified workspace dependencies (`.config/hakari.toml:4`).
- `hakari.toml` sets `workspace-hack-line-style = "workspace-dotted"` to control how hakari's output references the workspace hack (`.config/hakari.toml:5`).
- `hakari.toml` pins `dep-format-version = "4"` and `resolver = "2"`, with the format version requiring `cargo-hakari 0.9.22` or above (`.config/hakari.toml:7`, `.config/hakari.toml:8`, `.config/hakari.toml:9`).
- `hakari.toml` declares build `platforms` for `x86_64-unknown-linux-gnu` and `aarch64-apple-darwin`, described as platforms commonly used by developers (`.config/hakari.toml:13`, `.config/hakari.toml:14`, `.config/hakari.toml:15`).
- `hakari.toml` leaves exact-version output disabled via the commented-out `# exact-versions = true` line, keeping the default of semver ranges (`.config/hakari.toml:18`, `.config/hakari.toml:19`).
- `hakari.toml` excludes `service-protocol-wireshark-dissector` from workspace traversal and excludes third-party `tokio` to avoid pulling in `feature="test-util"` by default for non-test builds (`.config/hakari.toml:21`, `.config/hakari.toml:22`, `.config/hakari.toml:24`, `.config/hakari.toml:25`).
- `nextest.toml` sets the default profile's `slow-timeout` to a `period` of `60s` with `terminate-after = 3` (`.config/nextest.toml:1`, `.config/nextest.toml:2`).
---
## cargo hakari configuration
`hakari-package` selects the workspace-hack crate that receives the unified feature set (`.config/hakari.toml:4`):

```toml
hakari-package = "restate-workspace-hack"
workspace-hack-line-style = "workspace-dotted"
```

Format and resolver settings (`.config/hakari.toml:7`, `.config/hakari.toml:8`, `.config/hakari.toml:9`):

```toml
dep-format-version = "4"
resolver = "2"
```

| Parameter | Value | Notes (verbatim) |
|---|---|---|
| `hakari-package` | `"restate-workspace-hack"` | — |
| `workspace-hack-line-style` | `"workspace-dotted"` | — |
| `dep-format-version` | `"4"` | Format version for hakari's output. Version 4 requires cargo-hakari 0.9.22 or above. |
| `resolver` | `"2"` | — |
| `platforms` | `["x86_64-unknown-linux-gnu", "aarch64-apple-darwin"]` | Add triples corresponding to platforms commonly used by developers here. |
| `exact-versions` | commented out (`# exact-versions = true`) | Write out exact versions rather than a semver range. (Defaults to false.) |

Platform list, verbatim (`.config/hakari.toml:13`, `.config/hakari.toml:14`, `.config/hakari.toml:15`, `.config/hakari.toml:16`):

```toml
platforms = [
    "x86_64-unknown-linux-gnu",
    "aarch64-apple-darwin",
]
```

Traversal exclusions, verbatim (`.config/hakari.toml:21`, `.config/hakari.toml:22`, `.config/hakari.toml:23`, `.config/hakari.toml:24`, `.config/hakari.toml:25`, `.config/hakari.toml:26`):

```toml
[traversal-excludes]
workspace-members = ["service-protocol-wireshark-dissector"]
third-party = [
    # excluded to avoid pulling in feature="test-util" by default for non-test builds
    { name = "tokio" },
]
```

## nextest default profile
The whole file is two lines defining the default test profile's slow-test handling (`.config/nextest.toml:1`, `.config/nextest.toml:2`):

```toml
[profile.default]
slow-timeout = { period = "60s", terminate-after = 3 }
```

| Parameter | Value |
|---|---|
| `profile.default.slow-timeout.period` | `"60s"` |
| `profile.default.slow-timeout.terminate-after` | `3` |

**Covers:** `.config/hakari.toml`, `.config/nextest.toml`
