[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Tools
**In one sentence:** The `tools/` tree holds standalone developer/operator CLIs that convert OpenAPI v2→v3 docs, slim LiteLLM model pricing, generate API include-selectors from protobuf, assemble release notes/PR bodies/prerelease versions, and dump SQLite/Postgres schemas.

## Key points
- `convert-openapi` walks `<input-dir>` for `.json` files and writes converted v3 files preserving relative paths, requiring exactly `convert-openapi <input-dir> <output-dir>` (`tools/convert-openapi/main.go:27`, `tools/convert-openapi/main.go:42`, `tools/convert-openapi/main.go:101`).
- Before `openapi2conv.ToV3`, the converter strips `default` responses (plus auto-`200` when custom 2xx codes exist), `/_internal/` paths, `Internal`-tagged operations, and deprecated query params (`tools/convert-openapi/main.go:73`, `tools/convert-openapi/main.go:81`, `tools/convert-openapi/main.go:129`, `tools/convert-openapi/main.go:169`, `tools/convert-openapi/main.go:180`, `tools/convert-openapi/main.go:244`).
- The v3 output is post-processed to fixed `https://api.inngest.com/v2` + `http://localhost:8288/api/v2` servers, shortened public enum names matching the v2 gateway, `Min=1`/`Max=1000` on `GET /partner/accounts?limit`, and hand-authored examples from `docs/api_v2_examples.json` (`tools/convert-openapi/main.go:87`, `tools/convert-openapi/main.go:90`, `tools/convert-openapi/main.go:93`, `tools/convert-openapi/main.go:287`, `tools/convert-openapi/main.go:302`).
- `model-prices` slims a raw LiteLLM snapshot to only `input_cost_per_token`/`output_cost_per_token`, dropping `sample_spec`, entries missing either cost, and entries priced exactly zero/zero (`tools/model-prices/main.go:893`, `tools/model-prices/main.go:898`, `tools/model-prices/main.go:937`).
- `protoc-gen-inngest-includes` is a `protogen` plugin emitting `pkg/api/v2/include_selectors.gen.go` with one `<Method>Include` `uint8` type plus `Parse<Method>Include` per RPC whose `include` field is a repeated string with an `openapiv2` enum (`tools/protoc-gen-inngest-includes/main.go:1121`, `tools/protoc-gen-inngest-includes/main.go:1133`, `tools/protoc-gen-inngest-includes/main.go:1176`, `tools/protoc-gen-inngest-includes/main.go:1251`).
- `release-notes` is a `collect`/`build`/`pr-body`/`prerelease-command`/`prerelease-version` CLI that parses PR bodies and `cliff.toml` excludes, renders deterministic `## Release Notes` / `## Migration Notes` / `## Changelog` markdown, and preserves manual `release-note:`/`migration-note:` marker blocks (`tools/release-notes/main.go:2458`, `tools/release-notes/collect.go:1936`, `tools/release-notes/build.go:1544`, `tools/release-notes/pr_body.go:2938`).
- `schema-dump` regenerates `pkg/db/sqlite/schema.sql` and `pkg/db/postgres/schema.sql` by migrating a scratch DB (goose over `pkg/db/*/migrations`) and dumping it (`sqlite3 .schema`, `pg_dump --schema-only --no-owner --no-privileges`), then normalizing whitespace/version noise (`tools/schema-dump/main.go:3613`, `tools/schema-dump/sqlite.go:4152`, `tools/schema-dump/postgres.go:3917`).

---
## OpenAPI v2→v3 converter (`tools/convert-openapi`)
Entry point enforces two positional args (`tools/convert-openapi/main.go:27`):

```go
if len(os.Args) != 3 {
    log.Fatal("Usage: convert-openapi <input-dir> <output-dir>")
}
inputDir := os.Args[1]
outputDir := os.Args[2]
```

`convertOpenAPIFiles` creates the output dir, `filepath.WalkDir`s for `.json`, skips non-v2 files with a warning, then runs the cleanup → `ToV3` → fixup pipeline (`tools/convert-openapi/main.go:42`):

```go
removeDefaultResponses(&v2Doc)
removeInternalPaths(&v2Doc)
removeInternalOperations(&v2Doc)
removeDeprecatedQueryParameters(&v2Doc)
v3Doc, err := openapi2conv.ToV3(&v2Doc)
handleBasePath(&v2Doc, v3Doc)
shortenPublicEnumNames(v3Doc)
addParameterConstraints(v3Doc)
```

Cleanup rules: delete `op.Responses["default"]`, and delete `"200"` when `hasCustomStatusCodes` finds a non-`200` `2xx` key (`tools/convert-openapi/main.go:129`, `tools/convert-openapi/main.go:277`); delete any path with prefix `/_internal/` (`tools/convert-openapi/main.go:169`); nil out any operation tagged `"Internal"` via `hasTag` and drop the path when all seven methods are nil (`tools/convert-openapi/main.go:180`, `tools/convert-openapi/main.go:227`); drop query params whose `Extensions["deprecated"] == true` while keeping deprecated path params (`tools/convert-openapi/main.go:244`, `tools/convert-openapi/main.go:260`).

Fixups: `handleBasePath` ignores the v2 `basePath` and hard-codes two servers (`tools/convert-openapi/main.go:287`):

```go
servers := []*openapi3.Server{
    {URL: "https://api.inngest.com/v2", Description: "Production server"},
    {URL: "http://localhost:8288/api/v2", Description: "Development server"},
}
```

`addParameterConstraints` targets only `GET /partner/accounts` param `limit` and sets `Min=&1.0`, `Max=&1000.0` (`tools/convert-openapi/main.go:302`). Enum shortening derives `UPPER_SNAKE_` prefixes from schema names (`enumPrefixFromSchemaName`, `upperSnake`, `schemaHasEnumPrefix`, `sortedPublicEnumPrefixes`) and rewrites component schemas, parameters, request bodies, and responses (`tools/convert-openapi/main.go:325`, `tools/convert-openapi/main.go:352`, `tools/convert-openapi/main.go:427`).

Tests pin the examples file at `docs/api_v2_examples.json` (path→method→status→example, 3-digit codes, no `TODO` placeholders), that `applyExamples` never mutates its input and rejects unknown path/operation/response and `TODO` values, that deprecated query params are stripped but path params kept, and that e.g. `FUNCTION_RUN_STATUS_QUEUED` → `QUEUED` while `v2EnvType` (`PRODUCTION`/`TEST`/`BRANCH`) is left alone (`tools/convert-openapi/main_test.go:482`, `tools/convert-openapi/main_test.go:580`, `tools/convert-openapi/main_test.go:611`, `tools/convert-openapi/main_test.go:645`, `tools/convert-openapi/main_test.go:725`).

## Model pricing slimmer (`tools/model-prices`)
Documented as keeping only what `pkg/tracing/metadata/extractors` reads for AI cost estimation (`tools/model-prices/main.go:872`):

```go
const placeholderKey = "sample_spec"
type rawEntry struct {
    InputCostPerToken  *float64 `json:"input_cost_per_token"`
    OutputCostPerToken *float64 `json:"output_cost_per_token"`
}
type slimEntry struct {
    InputCostPerToken  float64 `json:"input_cost_per_token"`
    OutputCostPerToken float64 `json:"output_cost_per_token"`
}
```

| Flag | Default | Meaning |
|---|---|---|
| `-in` | `pkg/tracing/metadata/extractors/model_prices.json` | Raw snapshot to slim (`tools/model-prices/main.go:911`) |
| `-out` | `""` (= overwrite `-in` in place) | Slimmed destination (`tools/model-prices/main.go:912`) |

`run` skips `sample_spec`, entries with nil costs, and entries with both costs exactly `0` (a zero on only one side is kept), then writes `json.MarshalIndent` + trailing `\n` and prints `kept %d of %d entries (%d bytes -> %d bytes)` (`tools/model-prices/main.go:925`, `tools/model-prices/main.go:937`, `tools/model-prices/main.go:957`).

## Include-selector generator (`tools/protoc-gen-inngest-includes`)
Constants pin the output (`tools/protoc-gen-inngest-includes/main.go:1120`):

```go
generatedFilename = "pkg/api/v2/include_selectors.gen.go"
generatedPackage  = protogen.GoImportPath("github.com/inngest/inngest/pkg/api/v2")
endpointPackage   = protogen.GoImportPath("github.com/inngest/inngest/pkg/api/v2/apiv2endpoint")
```

`generate` sets `FEATURE_PROTO3_OPTIONAL`, collects `newSelectorSpec(methodName, methodName+"Include", includeValues)` per method, sorts by method, and emits one generated file (`tools/protoc-gen-inngest-includes/main.go:1137`, `tools/protoc-gen-inngest-includes/main.go:1192`). `includeValues` returns the `openapiv2` `enum` only when the input has a repeated (`IsList`) string `include` JSON field (`tools/protoc-gen-inngest-includes/main.go:1176`). `newSelectorSpec` rejects non-`lowerCamelCase` values and registers both the canonical and `snake_case` alias, erroring on ambiguous aliases (`tools/protoc-gen-inngest-includes/main.go:1196`). `emitSelectors` writes `type <X>Include uint8` + `iota + 1` consts, `var <method>IncludeSelector = NewIncludeSelector(map[string]<X>Include{...})`, and `func Parse<X>Include(value string)` (`tools/protoc-gen-inngest-includes/main.go:1251`). Helpers: `isLowerCamel`, `snakeCase`, `goName` (capitalize runs), `lowerFirst` (`tools/protoc-gen-inngest-includes/main.go:1225`, `tools/protoc-gen-inngest-includes/main.go:1237`, `tools/protoc-gen-inngest-includes/main.go:1317`, `tools/protoc-gen-inngest-includes/main.go:1334`). Tests assert `ListRuns` → values `["output","deferredFrom"]` plus `deferred_from` alias, snake-case rejection, and independent `ListRunsInclude`/`GetTraceInclude` types (`tools/protoc-gen-inngest-includes/main_test.go:1357`, `tools/protoc-gen-inngest-includes/main_test.go:1364`, `tools/protoc-gen-inngest-includes/main_test.go:1378`, `tools/protoc-gen-inngest-includes/main_test.go:1383`).

## Release-notes CLI (`tools/release-notes`)
Root command registers five subcommands (`tools/release-notes/main.go:2458`):

```go
Commands: []*cli.Command{
    collectCommand(), buildCommand(), prBodyCommand(),
    prereleaseCommandCommand(), prereleaseVersionCommand(),
},
```

Shared types (`tools/release-notes/types.go:3575`):

```go
type PullRequest struct {
    Number int `json:"number"`; Title string `json:"title"`
    URL string `json:"url,omitempty"`; Body string `json:"body,omitempty"`
    Files []string `json:"files,omitempty"`; Labels []string `json:"labels,omitempty"`
    MergeCommit string `json:"merge_commit,omitempty"`
    Description string `json:"description,omitempty"`
    ReleaseNote string `json:"release_note,omitempty"`
    MigrationNote string `json:"migration_note,omitempty"`
    Excluded bool `json:"excluded,omitempty"`
}
type NotesFile struct { PRs []PullRequest `json:"prs"` }
```

`collect` flags (`tools/release-notes/collect.go:1936`):

| Flag | Default | Meaning |
|---|---|---|
| `--input` | `""` | Read PR JSON from file instead of GitHub |
| `--output` | `""` | Write notes JSON (else stdout) |
| `--cliff` | `cliff.toml` | git-cliff config for path exclusions |
| `--range` | `""` | Git range e.g. `v1.2.3..HEAD` (required without `--input`) |
| `--repo` | `""` | `owner/name` for `gh` |

`collectNotesCommand` loads excludes, reads PRs, walks up to find `.github/pull_request_template.md`, splits each body into `description`/`release note`/`migration note`, marks `Excluded`, and writes indented `NotesFile` (`tools/release-notes/collect.go:1954`). Live collection runs `git log --first-parent --reverse --format=%s`, extracts numbers matching `\((#N)\)` or `Merge pull request #N` (deduped), then `gh pr view <n> --json number,title,url,body,files,labels,mergeCommit` per PR (`tools/release-notes/collect.go:2037`, `tools/release-notes/collect.go:2126`).

`build` flags (`tools/release-notes/build.go:1428`):

| Flag | Default | Required |
|---|---|---|
| `--notes` | — | yes |
| `--changelog` | `CHANGELOG.md` | no |
| `--tag` | — | yes |
| `--release-pr-body` | — | no |
| `--output` | — | no (else stdout) |

`ExtractChangelogSection` strips a leading `v`, matches `## [vX]` / `## [X]` / `## vX` / `## X`, and cuts at the next `## ` line (`tools/release-notes/build.go:1508`). `BuildReleaseNotes` errors on an empty changelog section, collects non-excluded normalized notes sorted by PR number, merges `release-note:manual-start/end` and `migration-note:manual-start/end` blocks from the release PR body, and always ends with `## Changelog` (`tools/release-notes/build.go:1544`, `tools/release-notes/build.go:1595`). Each note renders as `- [#N](URL) Title` plus two-space-indented body (`tools/release-notes/build.go:1619`).

Exclusions (`tools/release-notes/exclude.go:2220`): `ParseCliffExcludePaths` scans the `exclude_paths = [` block, skipping `#` comments and stripping trailing commas/quotes; `ShouldExcludePR` drops `chore(release): vX.Y.Z` titles (regex `^chore\(release\): v[0-9]+\.[0-9]+\.[0-9]+(?:[-+][0-9a-z.-]+)?$`), `cloud:`/`cloud(`/`internal:`/`internal(`/`noop:`/`noop(` titles, and PRs whose every file matches an exclude; `PathExcluded` treats trailing-`/` excludes as prefix matches and strips leading `./`.

PR-body parsing (`tools/release-notes/parse.go:2490`): headings are lowercased/singularized and only `description`, `release note(s)`, `migration note(s)` are kept (nested `###` stay inside the section); repeated sections concatenate with `\n\n`; `CleanMarkdownSection` removes `MENDRAL_SUMMARY` and `<!--...-->`; `RemoveTemplateText` drops lines also present in the template; `NormalizeNote` maps `""`/`none`/`n/a`/`na` (case/period-insensitive) to `""`; `ExtractMarkerBlock` returns the text between `<!-- <start> -->` and `<!-- <end> -->`.

`pr-body` flags (`tools/release-notes/pr_body.go:2852`): `--tag` (required), `--compare-url`, `--compare-label`, `--base` (default `main`), `--head` (default `release/next`), `--latest-tag`, `--preview` (required), `--existing-body`, `--output`. `RenderReleasePRBody` requires tag and non-empty preview, preserves prior manual blocks (minus placeholders), and emits `<!-- auto-release-pr -->`, `This PR prepares \`<tag>\`.`, compare/previous-tag/source/base lines, editable `### Additional Release/Migration Notes` marker blocks, and a `## Final Release Page Preview` `<details open>` preview block (`tools/release-notes/pr_body.go:2938`).

Prereleases (`tools/release-notes/prerelease.go:3174`): `PrereleaseComment{Matched, Channel, Version, DryRun}`; channels limited to `alpha|beta|rc`; version pattern `^v[0-9]+\.[0-9]+\.[0-9]+-(alpha|beta|rc)\.[0-9]+$`; `ParsePrereleaseComment` reads the first non-empty line (`/prerelease <channel> [<version>] [--dry-run]`); `NextPrereleaseVersion` normalizes the `v` prefix and returns `<stable>-<channel>.<max+1>`; `WriteGitHubOutputs` writes sorted `key=value` lines. `sortedKeys` is a `sort.Strings` wrapper (`tools/release-notes/sort.go:3535`).

## Schema dumps (`tools/schema-dump`)
Flags (`tools/schema-dump/main.go:3628`):

| Flag | Default |
|---|---|
| `--dialect` | `all` (`sqlite`\|`postgres`\|`all`) |
| `--sqlite-output` | `pkg/db/sqlite/schema.sql` |
| `--postgres-output` | `pkg/db/postgres/schema.sql` |
| `--postgres-image` | `postgres:16-alpine` |
| `--postgres-wait` | `30s` |

`run` dispatches on `dialect` and errors on anything else (`unsupported dialect %q`) (`tools/schema-dump/main.go:3649`). `writeSchemaFiles` requires ≥1 path, `MkdirAll(0750)`, writes `0644` (`tools/schema-dump/main.go:3665`); `splitOutputPaths` comma-splits, trims, drops empties/duplicates (`tools/schema-dump/main.go:3682`).

Postgres flow (`tools/schema-dump/postgres.go:3917`): random 12-byte hex password → testcontainers Postgres (`5432/tcp`, `POSTGRES_USER=postgres`, `POSTGRES_DB=inngest_schema_dump`, wait for `database system is ready to accept connections` ×2 + listening port) → DSN `postgres://postgres:<pw>@<host>:<port>/inngest_schema_dump?sslmode=disable` → poll `sql.Open("pgx")` + 2s `PingContext` every 500ms → goose `DialectPostgres` `Up` over `pkg/db/postgres/migrations` → `pg_dump --schema-only --no-owner --no-privileges --username postgres --dbname inngest_schema_dump` → `normalizePostgresDump` (collapse blanks, drop `\restrict`/`\unrestrict` and `Dumped from/by` version lines); empty result errors. SQLite flow (`tools/schema-dump/sqlite.go:4152`): temp `schema.db` → `sql.Open("sqlite", "file:...?cache=shared")` → goose `DialectSQLite3` `Up` over `pkg/db/sqlite/migrations` → `sqlite3 <db> .schema` → `normalizeSQLiteDump` (collapse blanks, drop `sqlite_sequence` statements). Tests assert the default outputs, `CREATE TABLE apps/spans` + `idx_spans_run_id` presence, pgdump normalization keeps `SET`/`CREATE SCHEMA`/`ALTER TABLE` while removing version/`\unrestrict` lines, and multi-output writes (`tools/schema-dump/main_test.go:3739`, `tools/schema-dump/main_test.go:3751`, `tools/schema-dump/main_test.go:3770`, `tools/schema-dump/main_test.go:3828`).

## Truncated files in this chunk
The chunk cuts these files short; only the visible prefixes are covered above, not the elided tails: `tools/convert-openapi/main.go` (truncated after `shortenPublicEnumContent`, ~4360 chars omitted), `tools/convert-openapi/main_test.go` (truncated mid-`TestShortenPublicEnumNames` assertions, ~1048 chars omitted).

**Covers:** `tools/convert-openapi`, `tools/model-prices`, `tools/protoc-gen-inngest-includes`, `tools/release-notes` (`build.go`, `collect.go`, `exclude.go`, `main.go`, `parse.go`, `pr_body.go`, `prerelease.go`, `sort.go`, `types.go`), `tools/schema-dump` (`main.go`, `postgres.go`, `sqlite.go`)
