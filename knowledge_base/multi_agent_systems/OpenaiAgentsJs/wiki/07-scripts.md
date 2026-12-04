> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory is the repo's build/CI tooling layer that validates changesets, enforces the released API contract, runs examples and managed integration tests, and pins runtime dependencies.
## Key points
- `changeset-validation-lite.mjs` requires a `.changeset/*.md` file whenever non-release-generated `packages/*` changes exist, ignoring version-only `package.json` diffs via `stripReleaseOnlyPackageJsonFields` (scripts/changeset-validation-lite.mjs:106).
- `clean-package-dists.mjs` deletes every `packages/<name>/dist` directory and `embedMeta.mts` regenerates `src/metadata.ts` with `METADATA = { name, version, versions }` including `@openai/` deps (scripts/clean-package-dists.mjs:395, scripts/embedMeta.mts:420).
- `prettier-changed.mjs` formats only changed/untracked `packages/`, `examples/`, `integration-tests/` `*.ts` files via `git diff --name-only --diff-filter=ACMR` plus `ls-files --others`, with `--check` mode (scripts/prettier-changed.mjs:460).
- `released-api-contract` surface, execution, and CLI modules implement `source|dist|package|promote` checks over `PUBLIC_PACKAGES`, comparing export condition trees, declaration surfaces, and runtime bindings for `import`/`require` (scripts/released-api-contract.mjs:2101).
- `released-api-contract.json` pins the `v0.14.3` baseline (`schemaVersion: 1`) with per-package `exports`, `optionalPeers`, and `selectedPublic*` policies (scripts/released-api-contract.json:1393).
- `run-example-starts.mjs` discovers and runs every `start*` script with `--dry-run/--filter/--include-interactive/--include-server/--include-audio/--include-external/--fail-fast/--print-auto-skip` plus `DEFAULT_AUTO_SKIP` and `CODEX_SANDBOX_AUTO_SKIP` lists (scripts/run-example-starts.mjs:2533).
- `run-integration-tests-managed.mjs` gates on `OPENAI_API_KEY_SOURCE=service-account`, starts an owned Verdaccio on port `4873`, and runs the 5-step `INTEGRATION_PIPELINE_STEPS`; `run-examples-workflow.sh` wraps example runs with `start|stop|status|logs|tail` and token-owned pid files (scripts/run-integration-tests-managed.mjs:3386, scripts/run-examples-workflow.sh:3331).
- `update-rclone-pin.mjs` fetches the latest stable rclone release past a 7-day cooldown, verifies `SHA256SUMS` against GitHub digests for 6 linux arches, and rewrites the `// BEGIN RCLONE RELEASE PIN` block in `inContainerMounts.ts` (scripts/update-rclone-pin.mjs:4743).
---
## Changeset validation
Covers `scripts/changeset-validation-lite.mjs` (374 lines, fully shown).

Parses `--base <ref> --head <ref> --help` (scripts/changeset-validation-lite.mjs:21):

```
Usage:
  pnpm changeset:validate-lite -- [--base <ref>] [--head <ref>]

Options:
  --base <ref>           Base ref or SHA (default: origin/main if available, else main).
  --head <ref>           Head ref or SHA (default: HEAD).
  --help                 Show this help text.
```

Exact function names: `parseArgs`, `readFileSafe`, `readFileFromGit`, `parseJsonSafe`, `cloneJsonValue`, `stripReleaseOnlyPackageJsonFields` (deletes only `version`), `isReleaseManagedPackageFile`, `hasMeaningfulPackageJsonChanges`, `collectRelevantPackageDirs`, `readEventPayload`, `listChangedFiles`, `listChangesetFiles`, `parseChangesetPackages` (scripts/changeset-validation-lite.mjs:50).

```
function isReleaseManagedPackageFile(filePath, dir) {
  return (
    filePath === `packages/${dir}/CHANGELOG.md` ||
    filePath === `packages/${dir}/package.json` ||
    filePath === `packages/${dir}/src/metadata.ts`
  );
}
```
(scripts/changeset-validation-lite.mjs:113). Buffer cap: `EXEC_MAX_BUFFER = Number(process.env.CHANGESET_MAX_BUFFER_BYTES || 50 * 1024 * 1024)` (scripts/changeset-validation-lite.mjs:16).

## Small build scripts
Covers `scripts/clean-package-dists.mjs` (fully shown), `scripts/embedMeta.mts` (fully shown), `scripts/prettier-changed.mjs` (fully shown).

| Script | Job | Key line |
|---|---|---|
| `clean-package-dists.mjs` | `rmSync(packages/<dir>/dist, { force: true, recursive: true })` | `const repoRoot = resolve(scriptDir, '..')` (scripts/clean-package-dists.mjs:391) |
| `embedMeta.mts` | writes `src/metadata.ts` from `package.json` | `dependencies.filter(([name]) => name.startsWith('@openai/') \|\| name === 'openai')` (scripts/embedMeta.mts:420) |
| `prettier-changed.mjs` | `pnpm exec prettier [--check\|--write] <changed .ts>` | `const TARGET_PREFIXES = ['packages/', 'examples/', 'integration-tests/']` (scripts/prettier-changed.mjs:460) |

Generated shape: `export const METADATA = { name, version, versions }; export default METADATA;` (scripts/embedMeta.mts:438).

## Released API contract
Covers `scripts/released-api-contract-surface.mjs`, `scripts/released-api-contract-execution.mjs`, `scripts/released-api-contract.mjs`, `scripts/released-api-contract.json`, `scripts/released-api-contract.test.mjs`. Truncated in chunk: surface file cut mid-content (~line 1386 of 1729), execution file cut (~line 944), CLI file cut at line 2145, `run-example-starts.mjs`, `run-integration-tests-managed.mjs` and its test cut mid-content; contents beyond the cuts are not described here.

```
export const PUBLIC_PACKAGES = [
  ['@openai/agents-core', 'agents-core'],
  ['@openai/agents-openai', 'agents-openai'],
  ['@openai/agents-realtime', 'agents-realtime'],
  ['@openai/agents-extensions', 'agents-extensions'],
  ['@openai/agents', 'agents'],
];
```
(scripts/released-api-contract-surface.mjs:957). Surface helpers: `collectConditionTargets`, `collectExportLeaves`, `validateExportLeafConditions`, `validateExportTreeTerminals`, `collectRuntimeConditionSets`, `resolveConditionalTarget`, `validatePackageExportTarget`, `compareConditionTrees`, `isPublicDeclaration`, `isReadonlyDeclarations` (scripts/released-api-contract-surface.mjs:994). Execution helpers: `cleanSubprocessEnv`, `compareRuntimeBindings`, `compareNamespaceBindingIdentity`, `compareConvenienceBindingIdentity`, `isUnsupportedOptionalPeerFormat`, `validatePublicSpecifiers`, `validateRuntime` (scripts/released-api-contract-execution.mjs:612). Single peer-format exception: `['@openai/agents-extensions/experimental/codex', '@openai/codex-sdk']` (scripts/released-api-contract-execution.mjs:608).

CLI: `released-api-contract.mjs <source|dist|package|promote> [options]` with `--contract <path>`, `--registry <default http://localhost:4873>`, `--version <version>` for `promote`, which requires local tag `v<version>` (scripts/released-api-contract.mjs:2096). Baseline JSON: `schemaVersion: 1`, `baseline.tag: v0.14.3`, per-package `version/integrity/exports/optionalPeers` plus `selectedPublicProperties`, `selectedPublicTypeAliases`, `selectedPublicObjectProperties` (scripts/released-api-contract.json:1393).

## Example runners
Covers `scripts/run-example-starts.mjs`, `scripts/run-examples-background.mjs` (fully shown), `scripts/run-examples-workflow.sh` (fully shown).

Flags: `--dry-run`, `--filter/-f`, `--include-server`, `--include-interactive`, `--include-audio`, `--include-external`, `--auto-input`, `--fail-fast`, `--verbose`, `--print-auto-skip` (scripts/run-example-starts.mjs:2533). Constants: `START_PATTERN = /^start(?::|$)/`, `SERVER_COMMAND_KEYWORDS = ['next','vite','serve','server','dev ']`, `EXTERNAL_STARTS = Set(['ai-sdk:start'])`, `EXCLUDED_STARTS` (live, realtime-react-native, realtime-next, ai-sdk-ui, nextjs, realtime-twilio, realtime-twilio-sip starts), `DEFAULT_AUTO_SKIP`, `CODEX_SANDBOX_AUTO_SKIP`, `DEFAULT_INTERACTIVE_INPUTS` (scripts/run-example-starts.mjs:2547). Env overrides: `EXAMPLES_INCLUDE_SERVER/INTERACTIVE/AUDIO/EXTERNAL`, `EXAMPLES_INTERACTIVE_MODE`, `EXAMPLES_AUTO_SKIP` (scripts/run-example-starts.mjs:2685).

Background supervisor: `runBackgroundSupervisor({ token, pidFile, script, log, runnerArguments, environment })`, args `--token/--pid-file/--script/--log` plus `--` passthrough, ownership file `<pid> <token> pending|ready`, SIGTERM then SIGKILL after 5s (scripts/run-examples-background.mjs:2923). Shell workflow commands: `start [--background] | stop | status | logs | tail [logfile] | help`, requires `OPENAI_API_KEY_SOURCE=service-account` plus `OPENAI_API_KEY`, defaults `EXAMPLES_CONCURRENCY=4`, `EXAMPLES_EXECA_TIMEOUT_MS=300000`, include `INTERACTIVE=1/SERVER=0/AUDIO=0/EXTERNAL=0` (scripts/run-examples-workflow.sh:3331).

## Managed integration tests
Covers `scripts/run-integration-tests-managed.mjs`, `scripts/run-integration-tests-managed.test.mjs` (both cut mid-content in chunk).

`VERDACCIO_PORT = 4873`, `VERDACCIO_URL = http://127.0.0.1:4873/` (scripts/run-integration-tests-managed.mjs:3386). `INTEGRATION_PIPELINE_STEPS`: `pnpm i` → `pnpm build:ci` → `pnpm local-npm:reset` → `pnpm local-npm:publish` → `pnpm test:integration` (last with `validated` env, rest `local`) (scripts/run-integration-tests-managed.mjs:3389). `validateServiceAccountEnvironment` throws exit 78 without the marker/key; `withoutOpenAIKey` strips the key from local children while the test step adds `OPENAI_AGENTS_RUN_STORAGE_MOUNT_INTEGRATION=1` (scripts/run-integration-tests-managed.mjs:3430). Refuses occupied ports without killing unowned processes; `waitForVerdaccio` requires an owned post-bind IPC readiness signal (scripts/run-integration-tests-managed.mjs:3621).

## Skill tests and rclone pin
Covers `scripts/run-repo-skill-tests.mjs` (fully shown), `scripts/tests/pnpm-parallel-cleanup.test.mjs` (fully shown), `scripts/tests/run-repo-skill-tests.test.mjs` (fully shown), `scripts/update-rclone-pin.mjs` (fully shown), `scripts/update-rclone-pin.test.mjs` (fully shown), `scripts/workflow-contracts.test.mjs` (fully shown).

`run-repo-skill-tests.mjs` runs python `unittest` suites for `implementation-kickoff`/`implementation-final-review` skills plus node `--test` suites, with `childEnvironment` isolating `PATH/SystemRoot/WINDIR/PATHEXT/LD_LIBRARY_PATH`, temp `HOME/TMPDIR`, `GIT_ALLOW_PROTOCOL=file`, `GIT_TERMINAL_PROMPT=0`, and `runSuites(selectedSuites)` returning 1 on first failure with temp cleanup (scripts/run-repo-skill-tests.mjs:4268). Rclone updater constants: `RCLONE_RELEASES_API`, `DEFAULT_COOLDOWN_DAYS = 7`, `RUNTIME_PIN_PATH = packages/agents-extensions/src/sandbox/shared/inContainerMounts.ts`, `PIN_BEGIN/END`, `RCLONE_ARCHES = ['386','amd64','arm','arm-v6','arm-v7','arm64']` (scripts/update-rclone-pin.mjs:4743). Functions: `requestHeaders`, `normalizeVersion`, `validateRequiredAssetCooldown`, `validateStableRelease`, `latestStableRelease`, `parseSha256s`, `validateAssetSha256s`, `fetchPin`, `renderPinBlock`, `replaceMarkedBlock`, `applyPin`, CLI `main(args)` with `--check/--version/--cooldown-days` (scripts/update-rclone-pin.mjs:4753). Workflow contracts test asserts shell aliases stay manual (`node local-shell.ts` + auto-skip), Codex sandbox skips, pnpm `examples:workflow:*` scripts, and refusal on unowned pids (scripts/workflow-contracts.test.mjs:5375).

**Covers:** scripts/changeset-validation-lite.mjs, scripts/clean-package-dists.mjs, scripts/embedMeta.mts, scripts/prettier-changed.mjs, scripts/released-api-contract-surface.mjs, scripts/released-api-contract-execution.mjs, scripts/released-api-contract.json, scripts/released-api-contract.mjs, scripts/released-api-contract.test.mjs, scripts/run-example-starts.mjs, scripts/run-examples-background.mjs, scripts/run-examples-workflow.sh, scripts/run-integration-tests-managed.mjs, scripts/run-integration-tests-managed.test.mjs, scripts/run-repo-skill-tests.mjs, scripts/tests/pnpm-parallel-cleanup.test.mjs, scripts/tests/run-repo-skill-tests.test.mjs, scripts/update-rclone-pin.mjs, scripts/update-rclone-pin.test.mjs, scripts/workflow-contracts.test.mjs
