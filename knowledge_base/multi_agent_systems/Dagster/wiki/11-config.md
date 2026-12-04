[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Config
**In one sentence:** The `config/` component provides the canonical shared Ruff lint/format configuration extended by both the OSS and internal repos.
## Key points
- `config/` holds the canonical shared Ruff configuration for the Dagster codebase, extended by both the OSS repo and the internal repo (`config/ruff.toml:13`).
- The file lives in the `config/` subdirectory to prevent Ruff auto-discovery from bypassing per-file-ignores in `pyproject.toml` (`config/ruff.toml:16-18`).
- Consumers extend it via `extend = "./config/ruff.toml"` for OSS or `extend = "dagster-oss/config/ruff.toml"` for internal, then override `[tool.ruff]` sections (`config/ruff.toml:21-22`).
- Base settings pin `target-version = "py310"`, `line-length = 100`, and `required-version = "0.16.2"` (`config/ruff.toml:30-37`).
- Lint mode enables `preview = true` with `explicit-preview-rules = true` so preview rules such as `DOC102` and `PLW1514` must be selected by exact code (`config/ruff.toml:45-46`, `config/ruff.toml:134`, `config/ruff.toml:146`).
- The `ignore` list disables docstring rules `D100-D107` and `D401`, plus `E402`, `E501`, `E721`, `E722`, `E731`, `PERF203`, `RUF005`, `RUF012`, and temporary disables `D200`, `D205`, `D417`, `PERF402` (`config/ruff.toml:48-106`).
- The `select` list appends to Ruff defaults (`E`, `F`) with `A001`, `A002`, `D`, `I001`, `TID252`, `PERF`, `PLE`, `PLW`, `INP001`, `RUF`, `SLF001`, `TCH`, `TID251`, `T20`, `UP`, `W605`, plus exact-code preview rules `DOC102` and `PLW1514` (`config/ruff.toml:110-190`).
- Banned-API and import rules forbid all relative imports, ignore builtin `id`, ban `__future__.annotations` and raw `yaml.safe_load`/`yaml.load` in favor of `dagster_shared.yaml_utils.safe_load_yaml`, and enforce Google docstring convention with isort `combine-as-imports`, `force-wrap-aliases`, and `split-on-trailing-comma = false` (`config/ruff.toml:192-222`).
---
## Base settings
Sets the lowest supported Python target, codebase-wide line length, and pinned Ruff version:

```toml
target-version = "py310" # config/ruff.toml:30
line-length = 100 # config/ruff.toml:34
required-version = "0.16.2" # config/ruff.toml:37
```

| Parameter | Value | Notes |
|---|---|---|
| `target-version` | `"py310"` | Lowest supported Python version (`config/ruff.toml:30`) |
| `line-length` | `100` | Codebase-wide default; overridable per package (`config/ruff.toml:34`) |
| `required-version` | `"0.16.2"` | Fail if Ruff is not this version (`config/ruff.toml:37`) |

Placement and extension contract:

```toml
# NOTE: This file lives in config/ subdirectory to prevent ruff from
# auto-discovering it. Ruff looks for ruff.toml in the project root, and if
# found, would bypass the per-file-ignores in pyproject.toml.
# To override settings:
#   - Add `extend = "./config/ruff.toml"` (for OSS) or `extend = "dagster-oss/config/ruff.toml"` (for internal)
```

**Covers:** `config/ruff.toml:10-22`

## Lint preview mode
Enables preview behavior for stable rules while requiring exact-code selection for preview rules:

```toml
[lint] # config/ruff.toml:39
preview = true # config/ruff.toml:45
explicit-preview-rules = true # config/ruff.toml:46
```

| Flag | Value | Effect |
|---|---|---|
| `preview` | `true` | Tighter detection and additional autofixes such as `PERF401` loop-to-comprehension transform (`config/ruff.toml:41-43`) |
| `explicit-preview-rules` | `true` | Prefix selectors like `PERF` do not sweep unrelated preview rules; preview rules need exact codes (`config/ruff.toml:43-45`) |

**Covers:** `config/ruff.toml:39-46`

## Lint ignore list
Disables public-docstring, style, and selected lint rules, plus temporary docstring/performance disables:

```toml
ignore = [ # config/ruff.toml:48
  "D100", "D101", "D102", "D103", "D104", "D105", "D106", "D107", # config/ruff.toml:53-60
  "D401", # config/ruff.toml:63
  "E402", # config/ruff.toml:67
  "E501", # config/ruff.toml:71
  "E721", # config/ruff.toml:75
  "E722", # config/ruff.toml:78
  "E731", # config/ruff.toml:83
  "PERF203", # config/ruff.toml:86
  "RUF005", # config/ruff.toml:89
  "RUF012", # config/ruff.toml:93
  "D200", "D205", "D417", # config/ruff.toml:99-101
  "PERF402", # config/ruff.toml:104
]
```

| Code | Reason given |
|---|---|
| `D100-D107` | Python sense of "public" differs from `@public`; needs custom plugin (`config/ruff.toml:50-52`) |
| `D401` | Imperative-mood rule overly restrictive (`config/ruff.toml:62`) |
| `E402` | `warnings.filterwarnings` calls precede imports (`config/ruff.toml:65-66`) |
| `E501` | Fires for comments the formatter will not auto-wrap (`config/ruff.toml:69-70`) |
| `E721` | `== type(None)` clearer than `isinstance` in places (`config/ruff.toml:73-74`) |
| `E722` | Maximally generic exception catches intended (`config/ruff.toml:77`) |
| `E731` | Lambda assignment more readable given formatting rules (`config/ruff.toml:80-82`) |
| `PERF203` | Try-except-in-loop used widely with negligible cost (`config/ruff.toml:85`) |
| `RUF005` | Existing concatenations allowed (`config/ruff.toml:88`) |
| `RUF012` | False positives for DSL attr defaults (`config/ruff.toml:91-92`) |
| `D200`, `D205`, `D417` | Too many violations; enable after fixes (`config/ruff.toml:97-98`) |
| `PERF402` | No autofix; enable after manual fixes (`config/ruff.toml:103`) |

**Covers:** `config/ruff.toml:48-106`

## Lint select list
Appends to the default `E` and `F` rules (`config/ruff.toml:108-109`):

```toml
select = [ # config/ruff.toml:110
  "A001", "A002", # config/ruff.toml:114-115
  "B012", # config/ruff.toml:119
  "B018", # config/ruff.toml:122
  "B035", # config/ruff.toml:125
  "D", # config/ruff.toml:129
  "DOC102", # config/ruff.toml:134
  "E", # config/ruff.toml:137
  "F", # config/ruff.toml:140
  "PLW1514", # config/ruff.toml:146
  "I001", # config/ruff.toml:149
  "TID252", # config/ruff.toml:152
  "PERF", # config/ruff.toml:155
  "PLE", "PLW", # config/ruff.toml:159
  "INP001", # config/ruff.toml:162
  "RUF", # config/ruff.toml:169
  "SLF001", # config/ruff.toml:173
  "TCH", # config/ruff.toml:177
  "TID251", # config/ruff.toml:180
  "T20", # config/ruff.toml:183
  "UP", # config/ruff.toml:186
  "W605", # config/ruff.toml:189
]
```

| Code | Meaning stated |
|---|---|
| `A001`, `A002` | Shadowing builtins by variables/arguments; attributes OK (`A003` excluded) (`config/ruff.toml:112-115`) |
| `B012` | Jump statements in `finally` can swallow exceptions (`config/ruff.toml:117-118`) |
| `B018` | Unassigned expressions typically bugs (`config/ruff.toml:121`) |
| `B035` | Static key reuse in dict comprehensions (`config/ruff.toml:124`) |
| `D` | Docstring rules, narrowed by `convention = "google"` (`config/ruff.toml:127-129`) |
| `DOC102` | Preview rule catching `Args:` entries without matching parameters (`config/ruff.toml:131-133`) |
| `PLW1514` | Preview rule flagging `open()` without explicit `encoding=` (`config/ruff.toml:142-145`) |
| `I001` | Improperly sorted imports (`config/ruff.toml:148`) |
| `TID252` | Bans relative imports (`config/ruff.toml:151-152`) |
| `PERF` | Perflint rules (`config/ruff.toml:154`) |
| `PLE`, `PLW` | Pylint Convention/Error/Warning subset (`config/ruff.toml:156-158`) |
| `INP001` | Packages have `__init__.py` files (`config/ruff.toml:161`) |
| `RUF` | Ruff-specific checks (`config/ruff.toml:167-168`) |
| `SLF001` | Private `_`-prefixed member access (`config/ruff.toml:171-172`) |
| `TCH` | Auto-sort imports into `TYPE_CHECKING` blocks (`config/ruff.toml:175-176`) |
| `TID251` | Banned APIs (see table below) (`config/ruff.toml:179`) |
| `T20` | Disallows `print` debugging statements (`config/ruff.toml:182`) |
| `UP` | Pyupgrade syntax upgrades (`config/ruff.toml:185`) |
| `W605` | Invalid escape sequences (`config/ruff.toml:188`) |

**Covers:** `config/ruff.toml:108-190`

## Import, banned-API, docstring, and isort sections
Fine-grained tool subsections:

```toml
[lint.flake8-tidy-imports] # config/ruff.toml:192
ban-relative-imports = "all" # config/ruff.toml:194
builtins-ignorelist = ["id"] # config/ruff.toml:199
convention = "google" # config/ruff.toml:212
combine-as-imports = true # config/ruff.toml:218
split-on-trailing-comma = false # config/ruff.toml:221
force-wrap-aliases = true # config/ruff.toml:224
```

| Setting | Value | Notes |
|---|---|---|
| `ban-relative-imports` | `"all"` | Disallows all relative imports (`config/ruff.toml:193-194`) |
| `builtins-ignorelist` | `["id"]` | `id` used widely; builtin rarely wanted (`config/ruff.toml:198-199`) |
| `convention` | `"google"` | Google-style docstrings (`config/ruff.toml:209-212`) |
| `combine-as-imports` | `true` | Merges same-source `from foo import bar as baz` (`config/ruff.toml:216-217`) |
| `split-on-trailing-comma` | `false` | Allows auto-collapse on import removal (`config/ruff.toml:220-221`) |
| `force-wrap-aliases` | `true` | One `import bar as baz` per line for re-export `__init__.py` files (`config/ruff.toml:223-224`) |

Banned APIs (`config/ruff.toml:201-205`):

| Banned API | Required alternative and reason |
|---|---|
| `__future__.annotations` | Directly quote annotations instead (`config/ruff.toml:203`) |
| `yaml.safe_load` | Use `dagster_shared.yaml_utils.safe_load_yaml` — preserves date-like strings (GH-6465) (`config/ruff.toml:204`) |
| `yaml.load` | Use `dagster_shared.yaml_utils.safe_load_yaml` — `yaml.load` parses date-like strings as datetimes (GH-6465) (`config/ruff.toml:205`) |

No truncated files were noted in the chunk; the component's sole source file `config/ruff.toml` (218 lines) was fully present.
**Covers:** `config/ruff.toml:192-226`
