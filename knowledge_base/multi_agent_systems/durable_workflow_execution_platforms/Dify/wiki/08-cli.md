[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Cli
**In one sentence:** `difyctl` is an ESM TypeScript CLI that signs in with a browser device flow and then exposes every server-published catalog operation as a command with JSON results (`cli/README.md:3`, `cli/AGENTS.md:1`).
## Key points
- `difyctl` is the ESM TypeScript implementation of the Dify CLI client, packaged as `@langgenius/difyctl` (`cli/package.json:2`, `cli/AGENTS.md:1`).
- All runtime state lives in 12 kernel plugins (`argv global-flags env config session token catalog http ops output io commands`) built lazily through `Context.get(plugin)` and cached per invocation (`cli/AGENTS.md:8`, `cli/src/kernel/context.ts:19`).
- Every command extends `Command` (`cli/src/plugins/commands/command.ts:45`) with static `summary`, `effect`, `input`, `positional`, `examples` and instance `run(input, ctx)` (`cli/src/plugins/commands/command.ts:46-50`).
- The server catalog is cached locally as JSON, fingerprinted with sha256, and its operations become commands in the same tree as local commands (`cli/src/plugins/catalog/index.ts:38`, `cli/README.md:44`).
- Operation input is built from catalog `kind`/`bind`/`shape` metadata: the `call` flag table, `bind`-to-placement request builder, and kind-dispatched renderer have no op-specific branching (`cli/AGENTS.md:9`, `cli/src/call/flags.ts:22`, `cli/src/call/request.ts:24`).
- Login uses the OAuth device-code flow (`code.device_code`, `client_id`, poll/approve/token) with `--no-keyring`, `--no-wait`, `--resume`, `--insecure` modes and OS-keychain or `tokens.yml` storage (`cli/src/commands/login/index.ts:12-34`, `cli/src/auth/device-flow.ts:7-11`, `cli/README.md:89`).
- Distribution is per-commit `edge` binaries from Cloudflare R2 plus tagged `rc`/`stable` assets on GitHub Releases, named by `cli/package.json:difyctl.release` through `release-naming.mjs` and verified by sha256 checksums (`cli/README.md:7`, `cli/package.json:73`, `cli/scripts/release-naming.mjs:3288`).

---
## Runtime entry and kernel
Entry is `main(args, overrides, ctx)` (`cli/src/main.ts:9`):

```ts
export async function main(
  args: readonly string[],
  overrides: Iterable<Override> = [],
  ctx = new Context([...overrides, [argv, args]]),
): Promise<number>
```

It reads `globalFlags.flags.verbose`, runs `(await ctx.get(commands)).run()`, serializes failures with `printEnvelope(err, ioService, { verbose })`, then runs deferred cleanups in reverse (`cli/src/main.ts:14-30`). `bin/run.ts` wires `SIGINT` to `cancel` and swallows only `EPIPE` on stdout; `bin/dev.js` pins `DIFYCTL_CHANNEL=dev` and imports `src/main.ts` (`cli/bin/run.ts:10`, `cli/bin/dev.js:6`).

A plugin is `{ name, needs, build(ctx) }` where `needs` names the actual plugin values TypeScript checks against (`cli/src/kernel/plugin.ts:5`):

```ts
export function definePlugin<const Name extends string, T, const N extends readonly AnyPlugin[]>(
  spec: Plugin<Name, T, N>,
): Plugin<Name, T, N>
```

`Context.get(plugin)` returns the cached service, throws `kernel: cycle while building ${plugin.name}` on re-entry, builds once via `plugin.build(ctx)`, and caches it; `ctx.defer(fn)` queues post-command cleanup (`cli/src/kernel/context.ts:19-41`). Tests seed one service with `new Context([[plugin, mockService]])` (`cli/ARD.md:123`).

## Command framework and generated tree
Base class contract (`cli/src/plugins/commands/command.ts:45-51`):

```ts
export abstract class Command<S extends z.ZodObject = z.ZodObject> {
  static summary = ''
  static effect: CommandEffect | undefined = 'read'
  static input: z.ZodObject = z.object({})
  static positional: readonly string[] = []
  static examples: readonly Example[] = []
  abstract run(input: z.infer<S>, ctx: CommandContext): Promise<CommandResult>
}
```

`CommandEffect = 'read' | 'write' | 'destructive'` (`cli/src/plugins/commands/command.ts:17`); a command returns the value to print or an `Outcome(code, body)` when it already wrote output or needs a non-zero exit (`cli/src/plugins/commands/command.ts:27`). `Command.finalize(input, path)` validates against the Zod `input` schema and throws `ErrorCode.InputInvalid` with `helpHint(...path)` (`cli/src/plugins/commands/command.ts:67`).

The runtime registry is generated: `src/commands/<topic>/<verb>/index.ts` folders are discovered by `discoverCommands(commandsDir)`, mapped with `pathToTokens`/`tokensToIdentifier`, assembled by `buildTree`, and emitted by `formatModule` to `src/commands/tree.generated.ts` (`cli/scripts/generate-command-tree.ts:1341`, `cli/scripts/generate-command-tree.ts:1214`, `cli/scripts/generate-command-tree.ts:1227`, `cli/scripts/generate-command-tree.ts:1236`, `cli/scripts/generate-command-tree.ts:1310`). `pnpm tree:gen` regenerates, `pnpm tree:check` gates drift in CI, and loose `src/commands/*.ts` files or `_-prefixed` segments are rejected/skipped (`cli/ARD.md:129-132`, `cli/scripts/generate-command-tree.ts:1347`). Resolution, merging of static plus catalog trees, and suggestions live in `resolveCommand`, `nodeAt`, `mergeTrees`, `findSuggestions` (`cli/src/plugins/commands/registry.ts:39`, `cli/src/plugins/commands/registry.ts:70`, `cli/src/plugins/commands/registry.ts:99`, `cli/src/plugins/commands/registry.ts:200`).

Local commands (`cli/README.md:49-60`):

| Command | Purpose |
|---|---|
| `login` | Log in via the OAuth device flow |
| `logout` | Log out of the current session |
| `version` | Print the client and (if logged in) server versions |
| `use workspace <id>` | Pin the local session to a workspace |
| `get config [key]` | Print the local config, or one key |
| `set config <key> <value>` | Set a local config value |
| `unset config <key>` | Remove a local config value, restoring its default |
| `refresh cache` | Refetch the server catalog and replace the local cache |
| `delete cache` | Delete the local server catalog cache |
| `get skills` | List the skills in the collection |
| `install skills <dir>` | Write skills from the collection into a skills root (`--skill`) |

`difyctl` has no built-in business commands: `run.console_app.workflow` is `difyctl run console_app workflow` and input fields are flags such as `--app-id`, `--inputs`; a field colliding with `input stream only output verbose json help` passes through `--input` (`cli/README.md:44`).

## Catalog, ops and discovery
`CatalogService` exposes `{ path, loaded, fingerprint, op(id), opOrThrow(id), ops(), replace(bytes), clear() }` (`cli/src/plugins/catalog/index.ts:38`); cache path is `join(cacheDir, 'catalog', bareHost(server))` with `:` replaced by `_`, written atomically via `tmp + atomicReplace` with file mode `0600` and dir mode `0700` (`cli/src/plugins/catalog/index.ts:46`, `cli/src/plugins/catalog/index.ts:62`). `fingerprintOf(bytes)` is `sha256 hex` sent as `CATALOG_HEADER`; the http plugin refetches on `412` and on `404` when the catalog moved (`cli/src/plugins/catalog/index.ts:42`, `cli/AGENTS.md:8`).

`src/protocol/` is pure catalog-shape logic: ten shapes, kinds, bind, pins, fold, op-id dotted id plus spaced words (`cli/AGENTS.md:9`). Shape table (`cli/src/protocol/shape.ts:4`):

```ts
export const SHAPE = {
  String: 'string', Integer: 'integer', Number: 'number', Boolean: 'boolean',
  Enum: 'enum', File: 'file', List: 'list', Map: 'map',
  Object: 'object', Json: 'json',
} as const
```

with `shapeOf`, `propertiesOf`, `labelOf`, `coerceFor`, `isScalar`, `isRepeatable`, `takesValue` (`cli/src/protocol/shape.ts:94`, `cli/src/protocol/shape.ts:123`, `cli/src/protocol/shape.ts:127`, `cli/src/protocol/shape.ts:130`, `cli/src/protocol/shape.ts:133`, `cli/src/protocol/shape.ts:136`, `cli/src/protocol/shape.ts:139`).

Discovery is a pure id tree plus ranked search (`cli/AGENTS.md:9`): `tokenize` lowercases, splits on `[^a-z0-9]+`, drops stopwords, stems (`cli/src/discovery/search.ts:77`); fields are weighted `id:5 summary:3 example:2 input:1` (`cli/src/discovery/search.ts:17`); match rungs are exact `1`, term-prefix `0.6`, token-prefix `0.5`, typo `0.4` with BM25 `K1=1.2 B=0.75` (`cli/src/discovery/search.ts:33`, `cli/src/discovery/search.ts:45`). `difyctl help` is the map over this tree; `help <namespace>`, `help <words>`, `help <id>` (dotted or spaced), `--all`, `--full` select views (`cli/README.md:67`).

## Call pipeline: flags, request, render
Call-flag table (`cli/src/call/flags.ts:7`, `cli/src/call/flags.ts:22-37`):

```ts
export const CALL_FLAG = { Input: 'input', Stream: 'stream', Only: 'only', Output: 'output' } as const
```

| Flag | Schema | Kinds |
|---|---|---|
| `input` | `z.string().optional()` (JSON, `@file`, `@-` stdin) | all (`KINDS`) (`cli/src/call/flags.ts:23`) |
| `stream` | `z.boolean().optional()` | `sse` only (`cli/src/call/flags.ts:27`) |
| `only` | `z.array(z.string()).optional()` | `sse` only (`cli/src/call/flags.ts:30`) |
| `output` | `z.string().optional()` | `file` only (`cli/src/call/flags.ts:34`) |

`unsupportedFlags(kind, flags)` and `callOptionsSchema(kind)` filter by rendered kind, unknown kinds rendering as `object` (`cli/src/call/flags.ts:58`, `cli/src/call/flags.ts:66`).

Request building classifies every input key by `op.bind[key]` into `path/query/body/file` buckets, defaulting to `query` for `GET`/`DELETE` else `body`; unknown bind values throw `inputInvalid` before any byte is built (`cli/src/call/request.ts:24`, `cli/src/call/request.ts:36`). Path templating substitutes `{name}` with `encodeURIComponent`, query uses `append`, file fields become `FormData` parts with `field[key]` and `[]` suffix for many (`cli/src/call/request.ts:54`, `cli/src/call/request.ts:68`, `cli/src/call/request.ts:86`).

Rendering is kind-dispatched (`file list object text sse`) under `src/call/render/` with JSON and SSE decoding in `src/call/` (`cli/AGENTS.md:9`); `--stream` prints each event as one JSON line, `--only <event>` (repeatable) filters, otherwise events fold to `{status, text, outputs?, message_id?, conversation_id?, error?, hints}` (`cli/README.md:101`, `cli/README.md:105`).

## Auth, config, session and http
Login input (`cli/src/commands/login/index.ts:12-34`):

```ts
const INPUT = z.object({
  server: z.string().default(DEFAULT_HOST),
  no_browser: z.boolean().default(false),
  no_keyring: z.boolean().default(false),
  insecure: z.boolean().default(false),
  no_wait: z.boolean().default(false),
  resume: z.boolean().default(false),
})
```

Pending logins persist as `login-pending.yml` validated by `PENDING_SCHEMA { server, insecure, no_keyring, device_code }` with `NO_PENDING_MESSAGE = 'no pending login; start one with login --no-wait'` (`cli/src/commands/login/index.ts:38`, `cli/src/commands/login/index.ts:43`). Polling uses `DEFAULT_INTERVAL_MS=5_000`, `MAX_INTERVAL_MS=60_000`, `POLL_RETRY_ATTEMPTS=5`, `POLL_RETRY_INITIAL_MS=1_000`, `POLL_RETRY_CAP_MS=16_000`, doubling on `slow_down` and retrying `retry_5xx` with backoff (`cli/src/auth/device-flow.ts:7-11`, `cli/src/auth/device-flow.ts:36`, `cli/src/auth/device-flow.ts:88`).

Config (`cli/src/plugins/config/index.ts:14`, `cli/src/plugins/config/index.ts:23`):

```ts
export const CONFIG_SCHEMA = z.object({
  schema_version: z.literal(1).default(1),
  http: z.object({ timeout: z.number().int().positive().default(30_000) }).prefault({}),
}).strict()
export const CONFIG_KEYS = ['http.timeout'] as const
```

`get/set/unset config` operate on dotted paths; newer `schema_version` throws `ConfigSchemaUnsupported` with hint `upgrade difyctl to read this config file` (`cli/src/plugins/config/index.ts:90`, `cli/README.md:87`). OS paths are `${XDG_CONFIG_HOME:-$HOME/.config}/difyctl/` (Linux), `$HOME/.config/difyctl/` (macOS), `%APPDATA%\difyctl\` (Windows); files `0600`, dir `0700`; tokens in OS keychain else `tokens.yml` (`cli/README.md:83`, `cli/README.md:89`).

Env overrides (`cli/README.md:91-96`):

| Env var | Effect |
|---|---|
| `DIFY_SERVER` | Server base URL; with `DIFY_TOKEN`, skips interactive login |
| `DIFY_TOKEN` | Bearer token; requires `DIFY_SERVER` |
| `DIFY_WORKSPACE_ID` | Overrides the locally pinned workspace |
| `DIFY_OUTPUT` | `json` or `text`; overrides terminal/pipe detection |
| `DIFY_CONFIG_DIR` | Overrides the config directory |
| `DIFY_CACHE_DIR` | Overrides the catalog cache directory |

The `http` plugin (`http.request(build)`, `http.fetchCatalog()`) sends `difyctl/<version> (<platform>; <arch>; <channel>)` as User-Agent, attaches the catalog fingerprint header, maps `401→auth_expired`, `403→access_denied`, `429→rate_limited` with `LOGIN_HINT` (`cli/src/plugins/http/index.ts:20`, `cli/src/version/info.ts:29`, `cli/src/plugins/http/index.ts:52`).

## Errors, output and skills
Error taxonomy (`cli/src/errors/codes.ts:1`, `cli/src/errors/codes.ts:22`):

```ts
export const ErrorCode = { NotLoggedIn: 'not_logged_in', AuthExpired: 'auth_expired', AccessDenied: 'access_denied', UsageInvalidFlag: 'usage_invalid_flag', UsageMissingArg: 'usage_missing_arg', InputInvalid: 'input_invalid', ConfigInvalidKey: 'config_invalid_key', ConfigInvalidValue: 'config_invalid_value', ConfigSchemaUnsupported: 'config_schema_unsupported', CatalogUnavailable: 'catalog_unavailable', UnknownOp: 'unknown_op', NetworkConnection: 'network_connection', RateLimited: 'rate_limited', ServerError: 'server_error', KeyringUnavailable: 'keyring_unavailable', Unknown: 'unknown' } as const
export const ExitCode = { Success: 0, Generic: 1, Usage: 2, Auth: 4, Catalog: 6, RateLimited: 7 } as const
```

`exitFor(code)` maps via `CODE_TO_EXIT` with fallback `Generic` (`cli/src/errors/codes.ts:53`); throw `BaseError({ code, message, hint })` with `ErrorCode`, never raw `Error` (`cli/ARD.md:138`).

| Code | Meaning (`cli/README.md:108-113`) |
|---|---|
| 0 | Success |
| 1 | Error |
| 2 | Usage or input error |
| 4 | Not logged in, or forbidden |
| 6 | Catalog unavailable, or unknown operation id |
| 7 | Rate limited |

All output goes through `io { document, emit, notice, raw, streams }`; help/errors are text on a terminal and JSON in a pipe, `--json` or `DIFY_OUTPUT=json` forces JSON, results/streams are always JSON (`cli/ARD.md:171`, `cli/README.md:67`).

Skills come from repo-root `skills/` at the binary's build commit; `get skills` lists, `install skills <dir>` replaces whole skill folders, `--skill` (repeatable) selects, `--from` reads a GitHub folder URL or local folder (`cli/README.md:71`, `cli/README.md:74`).

## Distribution scripts
`release-naming.mjs` is the single source of truth for `tag/asset/checksums/tag-prefix/targets/channels/prerelease/github-env/edge-version/validate` with channels `stable alpha rc edge` and 5 targets (`linux-x64 linux-arm64 darwin-x64 darwin-arm64 windows-x64`, exe only on Windows) (`cli/scripts/release-naming.mjs:3287`, `cli/scripts/release-naming.mjs:3308`, `cli/package.json:76`). `release-build.sh` compiles `bin/run.ts` with `bun build --compile` injecting `__DIFYCTL_VERSION__/__CHANNEL__/__COMMIT__/__BUILD_DATE__` into `dist/bin/difyctl-v<ver>-<target>[.exe]` (`cli/scripts/release-build.sh:3232`, `cli/scripts/release-build.sh:3253`, `cli/scripts/release-build.sh:3262`). `release-r2-edge.mjs manifest|index` emits the R2 pointer and build ledger; installers (`install-r2.sh`, `install-r2.ps1`, `install-cli.sh`, `install.ps1`, `install-local.sh`) resolve `DIFYCTL_CHANNEL/DIFYCTL_VERSION/DIFYCTL_COMMIT` or `DIFY_VERSION/DIFYCTL_VERSION`, sha256-verify, and place `difyctl` on `PATH` (`cli/scripts/release-r2-edge.mjs:3648`, `cli/scripts/install-r2.sh:2286`, `cli/scripts/install-cli.sh:1473`).

Truncated in this chunk, not quoted beyond their headers: `cli/ARD.md`, `cli/scripts/e2e-provision.ts`, `cli/scripts/install-cli.test.ts`, `cli/src/plugins/commands/index.test.ts`, `cli/test/e2e/helpers/cli.ts`, `cli/test/e2e/setup/global-setup.ts`, `cli/test/fixtures/catalog-v2.json`, `cli/test/fixtures/catalog.json`, `cli/test/fixtures/dify-mock/server.test.ts`, `cli/test/fixtures/dify-mock/server.ts`.

**Covers:** `cli/README.md`, `cli/AGENTS.md`, `cli/ARD.md`, `cli/package.json`, `cli/bin/`, `cli/scripts/`, `cli/src/kernel/`, `cli/src/plugins/`, `cli/src/protocol/`, `cli/src/discovery/`, `cli/src/call/`, `cli/src/commands/`, `cli/src/auth/`, `cli/src/net/`, `cli/src/store/`, `cli/src/sys/`, `cli/src/skills/`, `cli/src/errors/`, `cli/src/version/`, `cli/src/util/`, `cli/test/`
