> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# memoryops and npm-package

**In one sentence:** `memoryops` defines the contract (request/result types and a four-method `Memories` interface) for the workspace's persistent keyed-note plane behind `bd remember/recall/forget/memories`, while `npm-package` ships the `@beads/bd` wrapper that downloads and runs the native `bd` binary from Node.js environments such as Claude Code for Web.

## Key points

- `memoryops` is the "persistent memory plane": the keyed notes that `bd remember`, `bd recall`, `bd forget` and `bd memories` store and read, and that `bd prime` injects into a session (`memoryops/doc.go:1-4`).
- Memories are user data, not settings: they share the config table but live under a reserved namespace, and the merge resolver auto-resolves a config conflict with `--theirs` only when every conflicted key carries the `kv.memory.` prefix, so memories converge on pull (`memoryops/doc.go:7-15`).
- The package carries only the user key; the storage encoding (`"dolt-phantoms"` → `kv.memory.dolt-phantoms`) is spelled only by implementations, with `kvkeys` as the single source of truth for the prefix (`memoryops/doc.go:17-25`).
- `Memories` is one role with four methods (`Remember`, `Recall`, `Forget`, `List`); probe and act share one transaction, so `Remember`'s `Replaced` and `Forget`'s `Value` are observed in the same transaction as the write or delete (`memoryops/memories.go:126-155`, `memoryops/memories.go:156-198`).
- There is deliberately no `ErrNotFound`: misses are result-carried (`RecallResult.Found`, `ForgetResult.Found`) because the storage seam cannot tell an absent row from an empty-string row; only `ErrValidation` exists, as an alias of `beadserrors.ErrValidation` (`memoryops/errors.go:22`, `memoryops/errors.go:24-36`).
- The npm package `@beads/bd` (version `1.3.0` in `package.json`) exposes `bd` through `bin/bd.js`, and runs `scripts/postinstall.js` after install to fetch the native binary (`npm-package/package.json:2-3`, `npm-package/package.json:6-10`).
- `postinstall.js` maps Node platform/arch to release names, downloads `beads_{VERSION}_{platform}_{arch}.{tar.gz|zip}` from GitHub releases, extracts, deletes the archive and verifies with `bd version`; it skips download when `CI` is set (`npm-package/scripts/postinstall.js:14-54`, `:265-268`, `:289-296`, `:310-314`).
- `bin/bd.js` is a thin passthrough: it spawns the native binary with `stdio: 'inherit'` and propagates the exit code (`npm-package/bin/bd.js:36-39`, `:46-51`). Docs say wrapping the native binary was chosen over WASM (`npm-package/README.md:108-115`).

---

## memoryops

### Build and package layout

`memoryops/BUILD.bazel` declares a `go_library` over `doc.go`, `errors.go`, `memories.go`, with the only dependency `//beadserrors` (`memoryops/BUILD.bazel:3-13`). A managed `go_srcs` filegroup (via `tools/bazel/go_srcs.py`, `make bazel-sync`) globs `**/*.go` (`memoryops/BUILD.bazel:15-26`).

```
go_library(
    name = "memoryops",
    srcs = ["doc.go", "errors.go", "memories.go"],
    importpath = "github.com/steveyegge/beads/memoryops",
    visibility = ["//visibility:public"],
    deps = ["//beadserrors"],
)
```

### doc.go: design rationale

- **Sibling of issueops**: memories are not settings, so they are not extra verbs on `issueops.WorkspaceConfig` (`memoryops/doc.go:5-15`).
- **No page**: a workspace holds tens of memories, so `List` returns a map with no order, limit or cursor; front doors sort keys. A paged reader for thousands of rows would be "a new role conversation" (`memoryops/doc.go:43-47`).
- **Imports**: stdlib plus `beadserrors` only, narrower than the issueops leaf rule ("internal/types and stdlib") (`memoryops/doc.go:27-34`). The sentinel is aliased through `beadserrors` instead of `issueops`, which keeps the memory plane from looking downstream of the issue plane; `beadserrors` imports stdlib only, enforced by a depguard rule (`memoryops/doc.go:35-42`).
- **Stability**: `EXPERIMENTAL`, not covered by the compatibility promise; "Pin an exact beads version" (`memoryops/doc.go:49-52`).

### errors.go

```go
var ErrValidation = beadserrors.ErrValidation
```
(`memoryops/errors.go:22`)

- An alias, not a second sentinel, so the HTTP problem classifier, `cmd/bd` error handling and the conformance suites keep matching one value (`memoryops/errors.go:5-10`).
- Re-exported so code holding only the `Memories` interface can classify a refusal (`memoryops/errors.go:12-16`).
- `ErrNotFound` is intentionally not re-exported. Misses are result-carried and the front doors translate: the CLI to its `SilentExit` contract, an HTTP door to a 404 (`memoryops/errors.go:24-36`).

### memories.go: types

| Type | Fields | Behavior (cited) |
|---|---|---|
| `RememberRequest` | `Key string`, `Content string` | Empty `Key` means derive it from `Content` via `internal/memoryapi.DeriveKey`; non-empty `Key` is used verbatim (no trimming, slugging or charset limit). Content empty after trimming is `ErrValidation`, as is content that derives no key (`"!!!"` derives to `""`). Content is stored verbatim (`memoryops/memories.go:6-26`) |
| `RememberResult` | `Key`, `Value`, `Replaced bool` | `Replaced` is observed in the same transaction as the write; a previous empty-string value reports `Replaced` true (`memoryops/memories.go:30-49`) |
| `RecallRequest` | `Key string` | Empty or whitespace-only key is `ErrValidation` (`memoryops/memories.go:55`) |
| `RecallResult` | `Key`, `Value`, `Found bool` | `Found` is `Value != ""`; an empty-string memory and an absent one are the same answer (`memoryops/memories.go:58-73`) |
| `ForgetRequest` | `Key string` | Empty key is `ErrValidation` (`memoryops/memories.go:77`) |
| `ForgetResult` | `Key`, `Value`, `Found bool` | `Value` is read in the same transaction as the delete; `Found` false means nothing was deleted and it is a result, not an error (`memoryops/memories.go:80-96`) |
| `ListRequest` | `Search string` | A memory matches when the lowercase of its key or value contains the lowercase of `Search`; the role owns the folding; `""` means everything (`memoryops/memories.go:99-109`) |
| `ListResult` | `Memories map[string]string` | User key (prefix stripped) to value; only the memory plane, never settings or generic `bd kv` rows; `"kv.memory.issue_prefix"` is a memory named `issue_prefix`; empty map, never nil (`memoryops/memories.go:112-124`) |

### memories.go: the `Memories` interface

```go
type Memories interface {
	Remember(ctx context.Context, req RememberRequest) (RememberResult, error)
	Recall(ctx context.Context, req RecallRequest) (RecallResult, error)
	Forget(ctx context.Context, req ForgetRequest) (ForgetResult, error)
	List(ctx context.Context, req ListRequest) (ListResult, error)
}
```
(`memoryops/memories.go:156-198`, signatures at `:172`, `:180`, `:189`, `:197`)

- **One role, four methods**: the promises refer to each other (what `Remember` stores is what `Recall` answers and `Forget` reports) (`memoryops/memories.go:128-133`).
- **No `MemoryReader` yet**: the read/write entitlement test answers "no"; a read-only consumer would be the day to mint one (`memoryops/memories.go:135-142`).
- **Shared transaction**: the shipped commands used two calls and ignored the first call's error; this role instead fails the write if the database cannot be read (`memoryops/memories.go:145-150`).
- **Contract**: result values are unspecified when error is non-nil; implementations never mutate caller-owned requests (`memoryops/memories.go:152-155`).
- **`Remember`** refusals in order: empty-after-trim content, then no derivable key with empty `Key`. It always writes even when the value is unchanged, because the merge resolver reads the write (`memoryops/memories.go:159-171`).
- **`Recall`** is a read: no history entry, no completion hook, no row change; unknown key is `Found` false with nil error (`memoryops/memories.go:175-180`).
- **`Forget`** of an unknown key succeeds with `Found` false and deletes nothing, including nothing from settings or generic kv; forgetting twice answers the same (`memoryops/memories.go:183-189`).
- **`List`** is a read; a miss is an empty map, never nil, never an error (`memoryops/memories.go:192-197`).

---

## npm-package

### Package manifest (`package.json`)

| Field | Value | Cite |
|---|---|---|
| `name` | `@beads/bd` | `npm-package/package.json:2` |
| `version` | `1.3.0` | `:3` |
| `main` / `bin.bd` | `bin/bd.js` | `:5-8` |
| `scripts.postinstall` | `node scripts/postinstall.js` | `:10` |
| `scripts.test` | `node scripts/test.js` | `:11` |
| `scripts.test:integration` | `node test/integration.test.js` | `:12` |
| `scripts.test:all` | `npm test && npm run test:integration` | `:13` |
| `engines.node` | `>=14.0.0` | `:36-38` |
| `os` | `darwin`, `linux`, `win32`, `android` | `:39-44` |
| `cpu` | `x64`, `arm64` | `:45-48` |
| `files` | `bin/`, `scripts/`, `README.md`, `LICENSE` | `:49-54` |
| `license` | `MIT` | `:26` |

`.npmignore` excludes `*.log`, `*.tar.gz`, `node_modules/`, `.DS_Store`, `.git/`, `.github/`, `test/`, `tests/`, `*.test.js`, `coverage/` (`npm-package/.npmignore:2-10`).

Note: several docs still quote version `0.21.5` (`npm-package/LAUNCH.md:3-5`, `npm-package/SUMMARY.md`), while `package.json` says `1.3.0`.

### bin/bd.js: the CLI wrapper

```js
const child = spawn(binaryPath, process.argv.slice(2), {
  stdio: 'inherit',
  env: process.env
});
```
(`npm-package/bin/bd.js:36-39`)

- `getBinaryPath()` picks `bd`, or `bd.exe` on `win32`, in the package's own `bin/` directory; if missing, it prints platform and architecture and exits 1 (`npm-package/bin/bd.js:9-29`).
- A spawn error exits 1; a signal exits 1; otherwise the child's exit code (or 0) is used (`npm-package/bin/bd.js:42-51`).

### scripts/postinstall.js: binary downloader

| Step | Detail | Cite |
|---|---|---|
| Version | `VERSION` read from `../package.json` | `npm-package/scripts/postinstall.js:10-11` |
| Platform map | `darwin`, `linux`, `android`, `win32`→`windows` (binary `bd.exe`); others throw `Unsupported platform` | `:14-37` |
| Arch map | `x64`→`amd64`, `arm64`→`arm64`; others throw `Unsupported architecture` | `:42-50` |
| URL | `archiveExt` = `zip` on windows else `tar.gz`; `beads_${releaseVersion}_${platformName}_${archName}.${archiveExt}` under `https://github.com/gastownhall/beads/releases/download/v${releaseVersion}/` | `:265-268` |
| Download | `downloadFile` follows 301/302 redirects; non-200 rejects with `Failed to download: HTTP <code>` | `:57-124` |
| Windows lock wait | `waitForFileAccess(filePath, timeoutMs = 30000)` polls every 200 ms on `EBUSY`/`EPERM` | `:160-179` |
| Extract (Unix) | `tar -xzf`, then `chmodSync(..., 0o755)` when not `win32` | `:127-150` |
| Extract (Windows) | `extractZip`: `maxRetries = 5`, `baseDelayMs = 500`, exponential backoff `baseDelayMs * Math.pow(2, attempt - 1)`, PowerShell `Expand-Archive`; polls up to 10×200 ms for file visibility (GH#2741) | `:182-244` |
| Cleanup and verify | deletes the archive, runs `"${binaryPath}" version` | `:287-296` |
| Failure | prints three fallbacks (manual release download, `scripts/install.sh`, opening an issue) and exits 1 | `:300-304` |
| CI | `if (!process.env.CI) install();` else logs `Skipping binary download in CI environment` | `:310-314` |

```js
// Run installation if not in CI environment
if (!process.env.CI) {
  install();
} else {
  console.log('Skipping binary download in CI environment');
}
```

### Tests (`scripts/test.js`, `test/integration.test.js`, `TESTING.md`)

- `scripts/test.js` is a smoke test: runs `node bin/bd.js version` and `node bin/bd.js --help` (`npm-package/scripts/test.js:12-20`).
- `test/integration.test.js` builds an isolated `TEST_DIR` under the OS temp directory (`npm-package/test/integration.test.js:19`). Visible tests: Test 1 package installation via `npm pack` and `npm install -g ... --prefix` (`:84`), Test 2 binary functionality (`:131`), Test 3 basic workflow (`:162`), Test 4 Claude Code for Web simulation (`:263`).
- Test 4 exports to `.beads/issues.jsonl`, deletes every other `.beads` entry, then runs `bd init --quiet --from-jsonl` and sets `export.interval 0s` (`:297`, `:306-311`, `:315`, `:338`).
- `TESTING.md` lists five integration tests including Platform Detection, and states the known limitations: no MCP server tests, current-platform only, network needed, and a 5-second JSONL debounce (`npm-package/TESTING.md:7-79`, `:325-330`). Its coverage table marks error handling "Partial" and MCP server "Not included" (`:312-323`).

**Truncated in the chunk:** `test/integration.test.js` is cut mid-Test 4 (around `integration.test.js:357`, "4072 more characters"), so the rest of Test 4 and Test 5 (Platform Detection) are not visible in the source for this page; Test 5 is described only through `TESTING.md`.

### Documentation files

| File | What it covers | Cite |
|---|---|---|
| `README.md` | install, quick start, common commands, platform support, WASM rationale | `npm-package/README.md:8-31`, `:90-96`, `:108-115` |
| `CLAUDE_CODE_WEB.md` | three setup options (SessionStart hook, manual, project-local), `go install` fallback, troubleshooting | `npm-package/CLAUDE_CODE_WEB.md:24-69`, `:166-175` |
| `INTEGRATION_GUIDE.md` | end-to-end SessionStart setup, agent prompt, comparison with markdown TODOs | `npm-package/INTEGRATION_GUIDE.md:16-36`, `:240-248`, `:307-336` |
| `PUBLISHING.md` | `npm login`, `npm publish --access public`, workflow, version sync, future GitHub Action | `npm-package/PUBLISHING.md:68-81`, `:94-126`, `:161-171` |
| `LAUNCH.md` | record of the first publish and maintainer follow-ups | `npm-package/LAUNCH.md:3-9`, `:100-111` |
| `SUMMARY.md` | implementation summary, design decisions, future enhancements | `npm-package/SUMMARY.md:152-193`, `:209-240` |
| `LICENSE` | MIT, "Copyright (c) 2025 Beads Contributors" | `npm-package/LICENSE:1-3` |

SessionStart hook recommended in `CLAUDE_CODE_WEB.md`:

```bash
npm install -g @beads/bd
if [ ! -d .beads ]; then
  bd init --quiet
fi
```
(`npm-package/CLAUDE_CODE_WEB.md:28-42`)

Fallback when postinstall cannot reach GitHub:

```bash
CGO_ENABLED=1 GOFLAGS=-tags=gms_pure_go go install github.com/steveyegge/beads/cmd/bd@latest
```
(`npm-package/CLAUDE_CODE_WEB.md:166-175`)

Why wrap the native binary: the docs list full feature parity, native speed and a single binary build over WASM (`npm-package/CLAUDE_CODE_WEB.md:236-244`; `npm-package/SUMMARY.md:152-193`).

**Platform support is stated inconsistently in the docs:** `README.md` lists Windows `amd64` only (`npm-package/README.md:90-96`), while `SUMMARY.md` lists Windows `amd64, arm64` (`npm-package/SUMMARY.md:57-60`); `postinstall.js` accepts any `x64`/`arm64` combination (`npm-package/scripts/postinstall.js:42-50`).

**Covers:** `memoryops/BUILD.bazel`, `memoryops/doc.go`, `memoryops/errors.go`, `memoryops/memories.go`, `npm-package/.npmignore`, `npm-package/CLAUDE_CODE_WEB.md`, `npm-package/INTEGRATION_GUIDE.md`, `npm-package/LAUNCH.md`, `npm-package/LICENSE`, `npm-package/PUBLISHING.md`, `npm-package/README.md`, `npm-package/SUMMARY.md`, `npm-package/TESTING.md`, `npm-package/bin/bd.js`, `npm-package/package.json`, `npm-package/scripts/postinstall.js`, `npm-package/scripts/test.js`, `npm-package/test/integration.test.js` (truncated)
