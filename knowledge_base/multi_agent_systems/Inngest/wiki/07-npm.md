> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# npm
**In one sentence:** The `npm/` directory packages the Go-built Inngest CLI binary as the `inngest-cli` npm distribution, downloading the platform-specific binary at install time via a postinstall script.
## Key points
- The package is published as `inngest-cli` with `bin` entries `inngest` and `inngest-cli` both pointing at `bin/inngest` (`npm/package.json:21-24`).
- `npm/bin/inngest` is a Node launcher that delegates to `bin/inngest.exe` on Windows via `execFileSync(exePath, process.argv.slice(2), { stdio: 'inherit' })`, and otherwise prints install-script recovery instructions (`npm/bin/inngest:10-34`).
- Runtime dependencies are `adm-zip`, `debug`, `node-fetch`, and `tar`, with TypeScript plus `@types/*` packages as devDependencies (`npm/package.json:38-50`).
- `npm/postinstall.ts` resolves the binary artifact from either `https://cli.inngest.com/artifact/v${version}/...` (CDN first) or `https://github.com/inngest/inngest/releases/download/v${version}/...` (fallback) (`npm/postinstall.ts:33-46`).
- Platform mapping supports only `linux`/`darwin` → `.tar.gz` and `win32` → `.zip`, and arch mapping supports only `arm64` → `arm64` and `x64` → `amd64`, throwing `Unsupported architecture` / `Unsupported platform` otherwise (`npm/postinstall.ts:15-44`).
- Unpack strategy is extension-dispatched: `.tar.gz` via `tar.extract({ cwd: targetPath })` piped from the response body, `.zip` via `new AdmZip(buffer)` + `zip.extractAllTo(targetPath, true)` (`npm/postinstall.ts:180-199`).
- `npm/postinstall.js` in the checkout is only an 11-line development stub that must be overwritten by `npm run build` (`tsc`), and `SKIP_POSTINSTALL` bypasses the download (`npm/postinstall.js:1-11`, `npm/postinstall.ts:218-222`).
- `npm/package-lock.json` was truncated in the source chunk (21156 more characters not shown), so full transitive dependency pins beyond the top-level entries were not verified.
---
## Package metadata and registry
`npm/package.json` (45 lines) declares the distribution identity and `npm/.npmrc` (4 lines) pins the publish registry:
```json
{
  "name": "inngest-cli",
  "version": "",
  "description": "The leading workflow orchestration platform. Run stateful step functions and AI workflows on serverless, servers, or the edge.",
  "license": "SEE LICENSE IN LICENSE.md",
  "scripts": {
    "prepublishOnly": "cp ../README.md .",
    "postinstall": "node postinstall.js",
    "build": "tsc"
  },
  "bin": {
    "inngest-cli": "./bin/inngest",
    "inngest": "./bin/inngest"
  }
}
```
```ini
//registry.npmjs.org/:_authToken=${NODE_AUTH_TOKEN}
registry=https://registry.npmjs.org/
always-auth=true
```
| Key | Value |
|---|---|
| `name` | `inngest-cli` (`npm/package.json:2`) |
| `bin.inngest` / `bin.inngest-cli` | `./bin/inngest` (`npm/package.json:21-24`) |
| `scripts.postinstall` | `node postinstall.js` (`npm/package.json:18`) |
| `scripts.build` | `tsc` (`npm/package.json:19`) |
| `scripts.prepublishOnly` | `cp ../README.md .` (`npm/package.json:17`) |
| `files` | `bin`, `LICENSE.md`, `postinstall.js` (`npm/package.json:30-34`) |
| `volta.node` | `24.13.0` (`npm/package.json:35-37`) |
| `dependencies` | `adm-zip ^0.5.10`, `debug ^4.3.4`, `node-fetch ^2.6.7`, `tar ^7.5.3` (`npm/package.json:38-43`) |
| `registry` | `https://registry.npmjs.org/` with `${NODE_AUTH_TOKEN}` (`npm/.npmrc:1-3`) |
`npm/.gitignore` (4 lines) excludes the fetched output from version control (`npm/.gitignore:1-3`):
```
node_modules
bin
postinstall.js
```
## Binary launcher shim
`npm/bin/inngest` (35 lines) handles the Windows case and the skipped-install-scripts case:
```js
if (process.platform === 'win32') {
  const exePath = join(__dirname, 'inngest.exe');
  if (existsSync(exePath)) {
    try {
      execFileSync(exePath, process.argv.slice(2), { stdio: 'inherit' });
      process.exit(0);
    } catch (err) {
      process.exit(err.status || 1);
    }
  }
}

console.error('Error: Inngest CLI binary not found.');
console.error('This happened because install scripts were skipped.');
console.error('one-off npx run:');
console.error('  NPM_CONFIG_CACHE=$(mktemp -d) npx --ignore-scripts=false inngest-cli@latest');
console.error('if you are using npm install:');
console.error('  npm rebuild --ignore-scripts=false inngest-cli');
process.exit(1);
```
## Postinstall downloader
`npm/postinstall.ts` (247 lines) is the real installer; `npm/tsconfig.json` (14 lines) compiles only it:
```json
{
  "include": ["postinstall.ts"],
  "compilerOptions": {
    "target": "es2016",
    "module": "commonjs",
    "esModuleInterop": true,
    "strict": true,
    "removeComments": true,
    "resolveJsonModule": true
  }
}
```
Arch/platform tables (`npm/postinstall.ts:15-44`):
```ts
const archMap: Partial<Record<typeof process.arch, string>> = {
  arm64: "arm64",
  x64: "amd64",
};
enum KnownExtension {
  Tar = ".tar.gz",
  Zip = ".zip",
}
const platformMap: Partial<
  Record<typeof process.platform, { platform: string; extension: KnownExtension }>
> = {
  linux: { platform: "linux", extension: KnownExtension.Tar },
  darwin: { platform: "darwin", extension: KnownExtension.Tar },
  win32: { platform: "windows", extension: KnownExtension.Zip },
};
```
| Function | Signature | Behavior |
|---|---|---|
| `getBinaryUrl` | `getBinaryUrl(source: "cdn" \| "github"): Promise<URL>` | Builds `https://cli.inngest.com/artifact/v${version}/inngest_${version}_${platform}_${arch}${extension}` or the `github.com/.../releases/download/v${version}/...` equivalent from `packageJson.version` (`npm/postinstall.ts:49-72`) |
| `getArchPlatform` | `getArchPlatform()` | Looks up `archMap[process.arch]` and `platformMap[process.platform]`; throws on unsupported values (`npm/postinstall.ts:80-102`) |
| `downloadBinary` | `downloadBinary(url: URL): Promise<Response>` | `fetch(url.href, { redirect: "follow" })`, resolves only on `res.status === 200`, else `Error downloading binary; invalid response status code` (`npm/postinstall.ts:110-139`) |
| `pipeBinaryToInstallLocation` | `pipeBinaryToInstallLocation(res: Response, originalUrl: URL): Promise<void>` | Extracts to `path.resolve("./bin")`; rejects with `No body to pipe` or `Unsupported extension` (`npm/postinstall.ts:147-216`) |
Top-level flow tries CDN then GitHub (`npm/postinstall.ts:218-246`):
```ts
if (process.env.SKIP_POSTINSTALL) {
  process.exit(0);
}
try {
  const binaryUrl = await getBinaryUrl("cdn");
  const req = await downloadBinary(binaryUrl);
  await pipeBinaryToInstallLocation(req, binaryUrl);
} catch (err) {
  const binaryUrl = await getBinaryUrl("github");
  const req = await downloadBinary(binaryUrl);
  await pipeBinaryToInstallLocation(req, binaryUrl);
}
```
`npm/postinstall.js` (11 lines) is explicitly a stub (`npm/postinstall.js:1-11`):
```
/**
 * Stub postinstall.js file to allow `npm install` to return successfully during
 * development.
 * This file should be overwritten before publishing via `npm run build`.
 */
```
## Truncated source note
- `npm/package-lock.json` (893 lines) was cut in the chunk after ~405 lines (`... (truncated, 21156 more characters)`); only the root `inngest-cli` entry (`hasInstallScript: true`, `bin`, direct dependencies) and the first transitive entries were visible, so the remainder of the lockfile is not covered here.
**Covers:** `npm/.gitignore`, `npm/.npmrc`, `npm/bin/inngest`, `npm/package.json`, `npm/package-lock.json` (truncated), `npm/postinstall.js`, `npm/postinstall.ts`, `npm/tsconfig.json`
