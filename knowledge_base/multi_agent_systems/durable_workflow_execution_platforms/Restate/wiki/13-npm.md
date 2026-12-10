> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# npm
**In one sentence:** The `npm/` component packages the prebuilt Restate binaries (`restate`, `restate-server`, `restatectl`) as platform-specific npm distributions fronted by tiny Node.js launcher shims.
## Key points
- `npm/` ships three user-facing npm wrappers — `@restatedev/restate` (CLI), `@restatedev/restate-server` (server), `@restatedev/restatectl` (admin tools) — each with `bin: lib/index.js` as its entry point (npm/restate/package.json:44, npm/restate-server/package.json:151, npm/restatectl/package.json:273).
- Each wrapper declares four platform `optionalDependencies` (`linux-x64`, `linux-arm64`, `darwin-x64`, `darwin-arm64`) pinned at version `0.5.1` so npm installs only the matching native binary package (npm/restate/package.json:79-84, npm/restate-server/package.json:186-191, npm/restatectl/package.json:309-314).
- Each `src/index.ts` shim resolves its native binary at runtime via `os.arch()` / `os.platform()` and `require.resolve('@restatedev/<pkg>-${op}-${arch}/bin/<exe>')`, throwing `Couldn't find application binary inside node_modules for ${op}-${arch}` when absent (npm/restate/src/index.ts:108-119, npm/restate-server/src/index.ts:215-228, npm/restatectl/src/index.ts:338-351).
- The `restate` and `restatectl` shims forward CLI args synchronously with `spawnSync(getExePath(), args, { stdio: "inherit" })` and exit with `processResult.status ?? 0` (npm/restate/src/index.ts:121-125, npm/restatectl/src/index.ts:353-357).
- The `restate-server` shim instead uses async `spawn(getExePath(), args, { stdio: "inherit" })`, re-exits on child `close`, and forwards `SIGINT`, `SIGTERM`, `SIGUSR1`, `SIGUSR2` to the child unless it already exited (npm/restate-server/src/index.ts:230-248).
- `npm/package.json.tmpl` is the template for the generated per-platform packages, parameterised by `${node_pkg}`, `${node_version}`, `${node_os}`, `${node_arch}` in `name`, `os`, and `cpu` fields (npm/package.json.tmpl:18-36).
- All three packages share identical toolchain settings: TypeScript `target es2016` / `module commonjs` compiled to `outDir lib`, plus `@scarf/scarf ^1.4.0` telemetry with `scarfSettings.skipTraversal: true` (npm/restate/tsconfig.json:134-144, npm/restate/package.json:66-71).
- `npm/.gitignore` excludes `node_modules`, `package-lock.json`, and the compiled `lib` output directory from version control (npm/.gitignore:9-11).
---
## Platform package template (`package.json.tmpl`)
Template stamped out per OS/arch binary package:

```json
{
  "name": "@restatedev/${node_pkg}",
  "version": "${node_version}",
  "os": ["${node_os}"],
  "cpu": ["${node_arch}"]
}
```

Exact substitution parameters:

| Parameter | Used in | Purpose |
|---|---|---|
| `${node_pkg}` | `name: "@restatedev/${node_pkg}"` (npm/package.json.tmpl:18) | Per-binary package name (e.g. `restate-linux-x64`) |
| `${node_version}` | `version` (npm/package.json.tmpl:19) | Synced native package version |
| `${node_os}` | `os` (npm/package.json.tmpl:31-33) | npm-supported OS gate |
| `${node_arch}` | `cpu` (npm/package.json.tmpl:34-36) | npm-supported CPU gate |

Fixed fields are `repository.url: git+https://github.com/restatedev/restate.git` (npm/package.json.tmpl:20-23), `publishConfig."@restatedev:registry": "https://registry.npmjs.org"` (npm/package.json.tmpl:24-26), `author: Restate Developers`, `license: BSL` (npm/package.json.tmpl:27-28).
## CLI wrapper (`restate/`)
`npm/restate/package.json:44-85` defines `@restatedev/restate` `0.5.1`, `"description": "The Restate CLI"`, `"bin": "lib/index.js"`, scripts `typecheck: tsc --noEmit`, `lint: eslint .`, `build: tsc`, `dev: npm run build && node lib/index.js`.

Launcher `npm/restate/src/index.ts:105-127`:

```ts
import { spawnSync } from "child_process";
import os from "node:os";

function getExePath() {
  const arch = os.arch();
  const op = os.platform();

  try {
    return require.resolve(`@restatedev/restate-${op}-${arch}/bin/restate`);
  } catch (e) {
    throw new Error(
      `Couldn't find application binary inside node_modules for ${op}-${arch}`,
    );
  }
}

function run() {
  const args = process.argv.slice(2);
  const processResult = spawnSync(getExePath(), args, { stdio: "inherit" });
  process.exit(processResult.status ?? 0);
}

run();
```

Build config `npm/restate/tsconfig.json:134-144` targets `es2016`, `commonjs`, `esModuleInterop: true`, `outDir: lib`, `strict: true`, `skipLibCheck: true`.
## Server wrapper (`restate-server/`)
`npm/restate-server/package.json:151-192` defines `@restatedev/restate-server` `0.5.1`, `"description": "The Restate server"`, same `bin`/`scripts` shape as the CLI wrapper, with `optionalDependencies` on `@restatedev/restate-server-linux-x64`, `-linux-arm64`, `-darwin-x64`, `-darwin-arm64` at `0.5.1`.

Launcher `npm/restate-server/src/index.ts:212-250` is the only async/signal-aware shim:

```ts
import { spawn } from "child_process";
import os from "node:os";

function getExePath() {
  const arch = os.arch();
  const op = os.platform();

  try {
    return require.resolve(
      `@restatedev/restate-server-${op}-${arch}/bin/restate-server`,
    );
  } catch (e) {
    throw new Error(
      `Couldn't find application binary inside node_modules for ${op}-${arch}`,
    );
  }
}

function run() {
  const args = process.argv.slice(2);
  const child = spawn(getExePath(), args, { stdio: "inherit" });
  child.on("close", (code) => {
    process.exit(code ?? 0);
  });

  const handleSignal = (signal: NodeJS.Signals) =>
    process.on(signal, () => {
      if (child.exitCode !== null) {
        return;
      }
      child.kill(signal);
    });

  (["SIGINT", "SIGTERM", "SIGUSR1", "SIGUSR2"] as NodeJS.Signals[]).forEach(
    (signal) => handleSignal(signal),
  );
}

run();
```

The `spawn` + `close`-handler plus `SIGINT/SIGTERM/SIGUSR1/SIGUSR2` forwarding (npm/restate-server/src/index.ts:232-247) keeps the long-lived server's exit code and shutdown signals faithful, unlike the one-shot `spawnSync` shims.
## Admin-tools wrapper (`restatectl/`)
`npm/restatectl/package.json:273-315` defines `@restatedev/restatectl` `0.5.1`, `"description": "Restate administration tools"`, same `bin`/`scripts`/`scarf` shape, with `optionalDependencies` on `@restatedev/restatectl-linux-x64`, `-linux-arm64`, `-darwin-x64`, `-darwin-arm64` at `0.5.1`.

Launcher `npm/restatectl/src/index.ts:335-359`:

```ts
import { spawnSync } from "child_process";
import os from "node:os";

function getExePath() {
  const arch = os.arch();
  const op = os.platform();

  try {
    return require.resolve(
      `@restatedev/restatectl-${op}-${arch}/bin/restatectl`,
    );
  } catch (e) {
    throw new Error(
      `Couldn't find application binary inside node_modules for ${op}-${arch}`,
    );
  }
}

function run() {
  const args = process.argv.slice(2);
  const processResult = spawnSync(getExePath(), args, { stdio: "inherit" });
  process.exit(processResult.status ?? 0);
}

run();
```

Build config `npm/restatectl/tsconfig.json:366-375` is identical to the other two wrappers (`es2016` / `commonjs` / `lib` output).
**Covers:** `npm/.gitignore`, `npm/package.json.tmpl`, `npm/restate/package.json`, `npm/restate/src/index.ts`, `npm/restate/tsconfig.json`, `npm/restate-server/package.json`, `npm/restate-server/src/index.ts`, `npm/restate-server/tsconfig.json`, `npm/restatectl/package.json`, `npm/restatectl/src/index.ts`, `npm/restatectl/tsconfig.json`
