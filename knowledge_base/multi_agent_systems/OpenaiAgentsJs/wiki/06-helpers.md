> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# helpers
**In one sentence:** The `helpers/` component provides test-only guardrails and Vitest/CI tooling that forbid unexpected stdout/stderr, bootstrap tracing-disabled tests, and map workspace packages, test concurrency, and review/CI profiles.
## Key points
- `installStdioGuard({ scope })` patches all seven console methods and both `process.stdout/write` and `process.stderr.write` to throw `Unexpected stdout/stderr during <scope>`, with `warn` only printing and `off` disabling the patch entirely (`helpers/tests/stdioGuard.ts:518`, `helpers/tests/stdioGuard.ts:521`, `helpers/tests/stdioGuard.ts:534`).
- Every test file installs the guard scoped to the current test name and re-asserts after each test via `beforeEach(install)` / `afterEach(assertNoStdioViolations)` so even caught writes or file-scoped fixture-cleanup writes still fail the run (`helpers/tests/console-guard.ts:12`, `helpers/tests/console-guard.ts:21`, `helpers/tests/console-guard.ts:26`).
- `guardGlobalSetup(setup)` wraps global setup/teardown with `scope: () => 'global setup'` / `'global teardown'`, always asserting violations and restoring patches, and the repo `setup()` uses it to dynamically import `setupTests()` (`helpers/tests/stdioGuard.ts:603`, `helpers/tests/stdioGuard.ts:606`, `helpers/tests/setup.ts:391`).
- `setupTests()` only calls `setTracingDisabled(true)` imported from `../../packages/agents-core/src/tracing` (`helpers/tests/setupTests.ts:402`, `helpers/tests/setupTests.ts:404`).
- `reviewTestProfile.ts` defines `REVIEW_TEST_PROFILE_ENV = 'OPENAI_AGENTS_TEST_PROFILE'` and a fixed 5-file `reviewOptionalTestFiles` list, where `isReviewTestProfile()` returns `true` only for `'review'`, `false` for unset/`'full'`, and throws otherwise (`helpers/vitest/reviewTestProfile.ts:1035`, `helpers/vitest/reviewTestProfile.ts:1037`, `helpers/vitest/reviewTestProfile.ts:1045`).
- `recommendedTestWorkers(availableWorkers)` returns `Math.max(1, Math.min(MAX_TEST_WORKERS, availableWorkers - 1))` with `MAX_TEST_WORKERS = 8` (`helpers/vitest/testConcurrency.ts:1112`, `helpers/vitest/testConcurrency.ts:1114`).
- `createWorkspacePackageAliases()` maps each `package.json` `exports` `dist/*.mjs|js` target to a `src/*.ts` source path, requires a `./dist/` prefix and an existing source file, and sorts longer subpath aliases before package roots (`helpers/vitest/workspacePackageAliases.ts:1257`, `helpers/vitest/workspacePackageAliases.ts:1312`, `helpers/vitest/workspacePackageAliases.ts:1326`).
- `codeChangeVerificationPolicy.test.ts` executes the live `test.yml` classifier `script: |` block in `node:vm` via `runFilter(eventName, options)` to lock sandbox policy, docs-vs-SDK routing, and required job identities (`helpers/vitest/codeChangeVerificationPolicy.test.ts:646`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:851`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:865`).
---
## Test stdio guard (`helpers/tests/`)
Patches console and raw streams so stray output cannot pass silently (`helpers/tests/stdioGuard.ts:518`, `helpers/tests/stdioGuard.ts:560`).

```ts
type ConsoleMethod = 'log' | 'info' | 'debug' | 'warn' | 'error' | 'dir' | 'dirxml'; // helpers/tests/stdioGuard.ts:415
type StreamKind = 'stdout' | 'stderr'; // helpers/tests/stdioGuard.ts:417
type InstallStdioGuardOptions = { scope: () => string }; // helpers/tests/stdioGuard.ts:432
type GlobalSetupCleanup = () => void | Promise<void>; // helpers/tests/stdioGuard.ts:436
```

```ts
const consoleToStream: Record<ConsoleMethod, StreamKind> = {
  log: 'stdout', info: 'stdout', debug: 'stdout',
  warn: 'stderr', error: 'stderr', dir: 'stdout', dirxml: 'stdout',
}; // helpers/tests/stdioGuard.ts:438
```

```ts
export function installStdioGuard({ scope }: InstallStdioGuardOptions): () => void {
  const mode = (process.env.TEST_STDIO_MODE ?? 'error').toLowerCase(); // helpers/tests/stdioGuard.ts:521
  if (mode === 'off') { return () => {}; } // helpers/tests/stdioGuard.ts:522
```

| `TEST_STDIO_MODE` | Behavior in `report(event)` (`helpers/tests/stdioGuard.ts:534`) | Test evidence |
|---|---|---|
| `error` (default) | push `Error` to `originals.violations`, `scheduleViolationCheck()`, then `throw error` | `consoleGuard.test.ts` fails on `console.dir`, `stdout.write`, caught writes (`helpers/tests/consoleGuard.test.ts:136`, `helpers/tests/consoleGuard.test.ts:250`, `helpers/tests/consoleGuard.test.ts:267`) |
| `warn` | `originals.stderrWrite(\`${error.message}\n\`)` and return, exit code stays `0` | preserves output across two test files, asserts both `console.warn: FIRST_WARN_OUTPUT` and `SECOND_WARN_OUTPUT` (`helpers/tests/consoleGuard.test.ts:210`) |
| `off` | early-return noop installer, no patching | `OFF_MODE_OUTPUT` passes with no `Unexpected stdout/stderr` (`helpers/tests/consoleGuard.test.ts:233`) |
| `unknown` (any other string) | falls through to error path | `stdout.write: UNKNOWN_MODE_OUTPUT` with scope `unknown` exits `1` (`helpers/tests/consoleGuard.test.ts:250`) |

Error text and formatting helpers (`helpers/tests/stdioGuard.ts:473`, `helpers/tests/stdioGuard.ts:481`, `helpers/tests/stdioGuard.ts:489`):

```ts
function truncate(message: string, maxLength = 200): string { // helpers/tests/stdioGuard.ts:473
function formatEvent(event: OutputEvent): string { // helpers/tests/stdioGuard.ts:481
function unexpectedOutput(event: OutputEvent, scope: string): Error { // helpers/tests/stdioGuard.ts:489
```

verbatim error template:

```ts
[
  `Unexpected stdout/stderr during ${scope}`, // helpers/tests/stdioGuard.ts:492
  ` - ${formatEvent(event)}`, // helpers/tests/stdioGuard.ts:493
  'Mock the console or stream method and assert its calls when output is intentional.', // helpers/tests/stdioGuard.ts:494
  'Set TEST_STDIO_MODE=off to disable this guard locally.', // helpers/tests/stdioGuard.ts:495
].join('\n'),
```

Deferred and caught-output handling uses a process-global slot so violations survive `try/catch` and fake timers (`helpers/tests/stdioGuard.ts:449`, `helpers/tests/stdioGuard.ts:500`, `helpers/tests/stdioGuard.ts:507`):

```ts
const originalsSymbol = Symbol.for('openai-agents.test-stdio-originals'); // helpers/tests/stdioGuard.ts:449
export function assertNoStdioViolations(): void { // helpers/tests/stdioGuard.ts:500
function scheduleViolationCheck(): void { // helpers/tests/stdioGuard.ts:507
  scheduleImmediate(() => { // helpers/tests/stdioGuard.ts:512
```

Stream patching still invokes the caller's callback in a `finally` block and returns `true`, which the `stream-callback` test relies on (`helpers/tests/stdioGuard.ts:560`, `helpers/tests/stdioGuard.ts:576`, `helpers/tests/consoleGuard.test.ts:345`):

```ts
try { report({ kind, source: 'stream', message: normalizeChunk(chunk, resolvedEncoding) }); }
finally { callback?.(); } // helpers/tests/stdioGuard.ts:576
return true; // helpers/tests/stdioGuard.ts:579
```

Per-test wiring (`helpers/tests/console-guard.ts:12`, `helpers/tests/console-guard.ts:21`, `helpers/tests/console-guard.ts:26`):

```ts
installStdioGuard({ scope: () => `test: ${expect.getState().currentTestName ?? '<unknown test>'}` });
beforeEach(() => { install(); });
afterEach(() => { assertNoStdioViolations(); });
```

The `consoleGuard.test.ts` harness copies both guard files into a temp fixture, symlinks `node_modules`, writes a `vitest.config.ts` with `setupFiles: ['./console-guard.ts']`, and runs `vitest run` via `execa` with `TEST_STDIO_MODE: 'error'` by default (`helpers/tests/consoleGuard.test.ts:49`, `helpers/tests/consoleGuard.test.ts:59`, `helpers/tests/consoleGuard.test.ts:82`).

## Test bootstrap (`helpers/tests/setup.ts`, `helpers/tests/setupTests.ts`)
Global setup delegates through the guard to avoid noisy imports (`helpers/tests/setup.ts:391`, `helpers/tests/setupTests.ts:402`):

```ts
import { guardGlobalSetup } from './stdioGuard'; // helpers/tests/setup.ts:389
export function setup() {
  return guardGlobalSetup(async () => {
    const { setupTests } = await import('./setupTests'); // helpers/tests/setup.ts:393
    return setupTests(); // helpers/tests/setup.ts:394
```

```ts
import { setTracingDisabled } from '../../packages/agents-core/src/tracing'; // helpers/tests/setupTests.ts:402
export function setupTests(): void { setTracingDisabled(true); } // helpers/tests/setupTests.ts:404
```

`guardGlobalSetup(setup)` installs with `scope: () => 'global setup'`, awaits `setup()`, then asserts and restores; if a cleanup is returned it re-wraps it with `scope: () => 'global teardown'` (`helpers/tests/stdioGuard.ts:603`, `helpers/tests/stdioGuard.ts:606`, `helpers/tests/stdioGuard.ts:620`).

## Review test profile (`helpers/vitest/reviewTestProfile.ts`)
Selects a small/slow subset to skip during review (`helpers/vitest/reviewTestProfile.ts:1035`, `helpers/vitest/reviewTestProfile.ts:1037`):

```ts
export const REVIEW_TEST_PROFILE_ENV = 'OPENAI_AGENTS_TEST_PROFILE'; // helpers/vitest/reviewTestProfile.ts:1035
export const reviewOptionalTestFiles = [
  'helpers/tests/consoleGuard.test.ts',
  'packages/agents-core/test/sandboxes/docker.test.ts',
  'packages/agents-core/test/sandboxes/unixLocal.git.test.ts',
  'packages/agents-core/test/sandboxes/unixLocal.process.test.ts',
  'packages/agents-core/test/sandboxes/unixLocal.signals.test.ts',
] as const; // helpers/vitest/reviewTestProfile.ts:1037
```

```ts
export function isReviewTestProfile(environment: NodeJS.ProcessEnv = process.env): boolean { // helpers/vitest/reviewTestProfile.ts:1045
export function reviewOptionalFilesForRoot(repositoryRoot: string, projectRoot: string): string[] { // helpers/vitest/reviewTestProfile.ts:1063
export function assertReviewOptionalFilesExist(repositoryRoot: string): void { // helpers/vitest/reviewTestProfile.ts:1077
```

| `OPENAI_AGENTS_TEST_PROFILE` | `isReviewTestProfile()` result (`helpers/vitest/reviewTestProfile.ts:1045`) |
|---|---|
| unset | `false` |
| `'full'` | `false` |
| `'review'` | `true` |
| any other (e.g. `'fast'`) | `throw Unsupported OPENAI_AGENTS_TEST_PROFILE value: fast` |

`reviewOptionalFilesForRoot(repositoryRoot, projectRoot)` computes a `prefix` from `relative(repositoryRoot, projectRoot)` and returns matching entries stripped of that prefix, so the repo root yields all 5 files, `packages/agents-core` yields 4 sandbox files, and `packages/agents-openai` yields `[]` (`helpers/vitest/reviewTestProfile.ts:1063`, `helpers/vitest/reviewTestProfile.test.ts:960`). `assertReviewOptionalFilesExist(repositoryRoot)` throws `Review-optional test file does not exist: <file>` when any entry is missing (`helpers/vitest/reviewTestProfile.ts:1077`). The companion test also pins `package.json` scripts (`vitest run --mode full`, `vitest --watch --mode watch`, `vitest run --mode review`) and `vitest.config.ts` assignments of `OPENAI_AGENTS_TEST_PROFILE = 'review'|'full'` (`helpers/vitest/reviewTestProfile.test.ts:996`).

## Test concurrency (`helpers/vitest/testConcurrency.ts`)
Single formula caps parallelism (`helpers/vitest/testConcurrency.ts:1112`, `helpers/vitest/testConcurrency.ts:1114`):

```ts
const MAX_TEST_WORKERS = 8; // helpers/vitest/testConcurrency.ts:1112
export function recommendedTestWorkers(availableWorkers: number): number {
  return Math.max(1, Math.min(MAX_TEST_WORKERS, availableWorkers - 1)); // helpers/vitest/testConcurrency.ts:1115
}
```

| `availableWorkers` | `recommendedTestWorkers()` (`helpers/vitest/testConcurrency.test.ts:1093`) |
|---|---|
| 1 | 1 |
| 2 | 1 |
| 4 | 3 |
| 8 | 7 |
| 14 | 8 |
| 32 | 8 |

## Workspace package aliases (`helpers/vitest/workspacePackageAliases.ts`)
Maps published exports to `src` so Vitest imports source instead of `dist` (`helpers/vitest/workspacePackageAliases.ts:1287`, `helpers/vitest/workspacePackageAliases.ts:1312`):

```ts
export type WorkspacePackage = { name: string; root: string; exports: Record<string, PackageExportTarget>; }; // helpers/vitest/workspacePackageAliases.ts:1208
const NODE_IMPORT_CONDITIONS = ['node', 'import', 'default', 'require'] as const; // helpers/vitest/workspacePackageAliases.ts:1219
function selectNodeImportTarget(target: PackageExportTarget): string | undefined { // helpers/vitest/workspacePackageAliases.ts:1226
function sourcePathForExport(workspacePackage: WorkspacePackage, exportPath: string, target: PackageExportTarget): string { // helpers/vitest/workspacePackageAliases.ts:1257
export function readWorkspacePackages(packagesDir: string): WorkspacePackage[] { // helpers/vitest/workspacePackageAliases.ts:1287
export function createWorkspacePackageAliases(workspacePackages: WorkspacePackage[]): Record<string, string> { // helpers/vitest/workspacePackageAliases.ts:1312
```

Rules enforced by `sourcePathForExport` (`helpers/vitest/workspacePackageAliases.ts:1257`): throw `has no Node-compatible import target` when no condition resolves; throw `does not point into dist: <target>` when not under `./dist/`; rewrite `./dist/*.mjs|js` to `src/*.ts` and throw `has no source entrypoint at <path>` when `existsSync` fails. `readWorkspacePackages(packagesDir)` reads each directory under `packages/`, requires `name` and `exports` in `package.json`, and sorts by `name` (`helpers/vitest/workspacePackageAliases.ts:1287`). `createWorkspacePackageAliases` builds `aliasName = <name><subpath>` (`.` becomes `''`, else `exportPath.slice(1)`) and sorts by descending length then locale so subpaths precede roots (`helpers/vitest/workspacePackageAliases.ts:1312`, `helpers/vitest/workspacePackageAliases.ts:1326`). Tests verify every export maps inside `packages/` through a `src` segment with no `dist`, that `@openai/agents-core/_shims` and `@openai/agents-realtime/_shims` point at `src/shims/shims-node.ts`, and that a `dist`-only package throws `has no source entrypoint` (`helpers/vitest/workspacePackageAliases.test.ts:1136`, `helpers/vitest/workspacePackageAliases.test.ts:1158`, `helpers/vitest/workspacePackageAliases.test.ts:1178`).

## Code-change verification policy (`helpers/vitest/codeChangeVerificationPolicy.test.ts`)
Policy-as-test that reads (not mocks) the skill and workflow files (`helpers/vitest/codeChangeVerificationPolicy.test.ts:646`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:768`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:801`):

```ts
const skillPath = resolve(rootDir, '.agents/skills/code-change-verification/SKILL.md'); // helpers/vitest/codeChangeVerificationPolicy.test.ts:646
const promptPath = resolve(rootDir, '.agents/skills/code-change-verification/agents/openai.yaml'); // helpers/vitest/codeChangeVerificationPolicy.test.ts:650
const workflowPath = resolve(rootDir, '.github/workflows/test.yml'); // helpers/vitest/codeChangeVerificationPolicy.test.ts:653
```

It asserts both skill and prompt contain `Never request elevated sandbox permissions for verification, and never retry with broader host access after a failure.` and the `run.sh` invocation `/usr/bin/env -u OPENAI_API_KEY bash .agents/skills/code-change-verification/scripts/run.sh` (`helpers/vitest/codeChangeVerificationPolicy.test.ts:657`). `runFilter(eventName, options)` extracts the `script: |` classifier from `test.yml` and runs it in `node:vm` with stubbed `context/core/github` to return `outputs.run_ci` (`helpers/vitest/codeChangeVerificationPolicy.test.ts:851`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:865`). Routing expectations include executable paths (e.g. `packages/agents-core/src/run.ts`, `examples/docs/tools.ts`) yielding `'true'`, editorial paths (e.g. `README.md`, `docs/README.md`, `docs/src/assets/light-logo.svg`) yielding `'false'`, rename checks on both `filename` and `previous_filename`, fail-closed defaults for empty/API-error/incomplete evidence, and the push 300-file comparison limit (`helpers/vitest/codeChangeVerificationPolicy.test.ts:674`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:735`, `helpers/vitest/codeChangeVerificationPolicy.test.ts:749`).

**Covers:** `helpers/tests/console-guard.ts`, `helpers/tests/consoleGuard.test.ts`, `helpers/tests/setup.ts`, `helpers/tests/setupTests.ts`, `helpers/tests/stdioGuard.ts`, `helpers/vitest/codeChangeVerificationPolicy.test.ts`, `helpers/vitest/reviewTestProfile.test.ts`, `helpers/vitest/reviewTestProfile.ts`, `helpers/vitest/testConcurrency.test.ts`, `helpers/vitest/testConcurrency.ts`, `helpers/vitest/workspacePackageAliases.test.ts`, `helpers/vitest/workspacePackageAliases.ts`
