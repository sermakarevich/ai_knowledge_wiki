[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory holds standalone maintenance, build, release, and recovery utilities that operate the repo's Redis queues, Docker/Helm artifacts, SDK docs bundle, and changeset release pipeline.
## Key points
- `batch-concurrency-cleaner.sh` loops forever to atomically detect and `SREM`-clean stale batch-concurrency entries that block batch processing after visibility-timeout reclaims (scripts/batch-concurrency-cleaner.sh:13-16, scripts/batch-concurrency-cleaner.sh:168-172).
- `recover-stuck-runs.ts` recovers runs dequeued into `currentConcurrency` but still `QUEUED` in Postgres by `ZADD`-ing them back to queue sorted sets and `SREM`-ing both concurrency sets, with dry-run when no write Redis URL is given (scripts/recover-stuck-runs.ts:1200-1205, scripts/recover-stuck-runs.ts:1282).
- `docker.mjs` loads local config via `varlock` and execs `docker compose`, with `--app-env` mode that injects app environment via stdin JSON (scripts/docker.mjs:421-422, scripts/docker.mjs:453-470).
- `enhance-release-pr.mjs` parses the raw changeset PR body, deduplicates multi-package entries, categorizes fix/feature/improvement/breaking, and merges `.server-changes/*.md` entries before emitting an enhanced PR body with raw output in `<details>` (scripts/enhance-release-pr.mjs:484-496, scripts/enhance-release-pr.mjs:586-600).
- `generate-github-release.mjs` turns the already-enhanced release PR body into a GitHub release with Upgrade commands, Docker image link, What's changed, package list, contributors, and compare link, refusing empty changelogs on stable releases (scripts/generate-github-release.mjs:848-860, scripts/generate-github-release.mjs:1091-1099).
- `bundleSdkDocs.ts` snapshots every page under the `Documentation` dropdown of `docs/docs.json` into `packages/trigger-sdk/docs/` so agents read version-pinned docs from `node_modules`, rebuilding from scratch and skipping pruned builds (scripts/bundleSdkDocs.ts:255-267, scripts/bundleSdkDocs.ts:304-314).
- `stamp-preview-version.mjs` rewrites every public `packages/*/package.json` to `0.0.0-preview-<sha>` and relaxes sibling `workspace:` specifiers to `workspace:*` so preview tarballs cannot collide with real semver ranges (scripts/stamp-preview-version.mjs:1568-1591, scripts/stamp-preview-version.mjs:1622-1654).
- Truncated in this chunk: `scripts/enhance-release-pr.mjs` (453 lines, cut after formatter) and `scripts/recover-stuck-runs.ts` (375 lines, cut mid-execute loop); no claims are made about their cut portions (20-scripts.md:839, 20-scripts.md:1504).
---
## Queue recovery and ops
Covers `batch-concurrency-cleaner.sh` (scripts/batch-concurrency-cleaner.sh:6) and `recover-stuck-runs.ts` (scripts/recover-stuck-runs.ts:1185).

`batch-concurrency-cleaner.sh` is a workaround for stale concurrency entries blocking batch processing, using a Lua script for atomic detection (scripts/batch-concurrency-cleaner.sh:13-16):

```bash
./batch-concurrency-cleaner.sh --read-redis <url> --write-redis <url> [--delay <seconds>] [--dry-run]
```

| Flag | Meaning |
|---|---|
| `--read-redis <url>` | Required read Redis URL (scripts/batch-concurrency-cleaner.sh:33-36) |
| `--write-redis <url>` | Required write Redis URL (scripts/batch-concurrency-cleaner.sh:37-40) |
| `--delay <seconds>` | Sleep between scans, default `DELAY=10` (scripts/batch-concurrency-cleaner.sh:25, scripts/batch-concurrency-cleaner.sh:41-44) |
| `--dry-run` | Report only, sets `DRY_RUN=true` (scripts/batch-concurrency-cleaner.sh:26, scripts/batch-concurrency-cleaner.sh:45-48) |
| `-h\|--help` | Prints usage and exits (scripts/batch-concurrency-cleaner.sh:49-52) |

Atomic stale detection checks one concurrency set against 12 in-flight shards (scripts/batch-concurrency-cleaner.sh:82-83):

```lua
local concurrency_key = KEYS[1]
local stale = {}
local members = redis.call("SMEMBERS", concurrency_key)
for _, msg_id in ipairs(members) do
  local found = false
  for i = 2, 13 do
    if redis.call("HEXISTS", KEYS[i], msg_id) == 1 then
      found = true
      break
    end
  end
  if not found then
    table.insert(stale, msg_id)
  end
end
return stale
```

The loop scans `engine:batch:concurrency:tenant:*`, evaluates the Lua script with 13 keys, and removes stale ids individually with `SREM` unless in dry-run (scripts/batch-concurrency-cleaner.sh:138-147, scripts/batch-concurrency-cleaner.sh:168-172):

```bash
INFLIGHT_KEYS="engine:batch:inflight:0:data"
for shard in 1 2 3 4 5 6 7 8 9 10 11; do
  INFLIGHT_KEYS="$INFLIGHT_KEYS engine:batch:inflight:$shard:data"
done
rcli_write SREM "$conc_key" "$sid" >/dev/null
```

Status counters aggregate `ZCARD engine:batch:master:$i` and `HLEN engine:batch:inflight:$i:data` across shards 0–11 (scripts/batch-concurrency-cleaner.sh:121-130).

`recover-stuck-runs.ts` targets runs stuck in `currentConcurrency` with `QUEUED` execution status after high DB load (scripts/recover-stuck-runs.ts:1191-1197). Usage and safety (scripts/recover-stuck-runs.ts:1218-1219, scripts/recover-stuck-runs.ts:1207-1210):

```
tsx scripts/recover-stuck-runs.ts <environmentId> <postgresUrl> <redisReadUrl> [redisWriteUrl]
```

| Parameter | Meaning |
|---|---|
| `<environmentId>` | Trigger.dev environment ID, e.g. `env_abc123` (scripts/recover-stuck-runs.ts:1213) |
| `<postgresUrl>` | PostgreSQL connection string (scripts/recover-stuck-runs.ts:1214) |
| `<redisReadUrl>` | Redis URL for reads (scripts/recover-stuck-runs.ts:1215) |
| `[redisWriteUrl]` | Optional write URL; omitted means dry-run, read-only (scripts/recover-stuck-runs.ts:1216, scripts/recover-stuck-runs.ts:1282) |

Recovery plan per stuck run is `ZADD` back to the queue sorted set plus two `SREM`s (scripts/recover-stuck-runs.ts:1458-1461, scripts/recover-stuck-runs.ts:1478-1497):

```ts
const queueKey = run.concurrencyKey
  ? `engine:runqueue:{org:${run.orgId}}:proj:${run.projectId}:env:${run.environmentId}:queue:${run.queue}:ck:${run.concurrencyKey}`
  : `engine:runqueue:{org:${run.orgId}}:proj:${run.projectId}:env:${run.environmentId}:queue:${run.queue}`;
const queueConcurrencyKey = `${queueKey}:currentConcurrency`;
const envConcurrencyKey = `engine:runqueue:{org:${environment.organizationId}}:proj:${environment.projectId}:env:${environmentId}:currentConcurrency`;
```

Stuck detection queries the latest valid `TaskRunExecutionSnapshot` per run and keeps `executionStatus === "QUEUED"` (scripts/recover-stuck-runs.ts:1396-1417). File truncated at 375 lines mid-execute loop; write-path details beyond `zadd`/`srem` setup are not covered here (20-scripts.md:1504).

## Local Docker and build helpers
Covers `docker.mjs`, `build-dockerfile.sh`, `start-prometheus.sh`, `retry-prisma-generate.mjs`, `update-e2e-package.sh` (scripts/docker.mjs:410, scripts/build-dockerfile.sh:191, scripts/start-prometheus.sh:1660, scripts/retry-prisma-generate.mjs:1507, scripts/update-e2e-package.sh:1764).

`docker.mjs` resolves repo root from the script URL and parses `--app-env` (scripts/docker.mjs:419-422):

```js
const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const args = process.argv.slice(2);
const appEnv = args[0] === "--app-env";
```

It loads config with `load --format json --compact`, filtered to `COMPOSE_*,CONTAINER_PREFIX,*_HOST_PORT,DB_*VOLUME,REPLICA_APPLY_DELAY,GOOSE_COMMAND` unless `--app-env` (scripts/docker.mjs:424-435), escapes `$` as `$$` for Compose interpolation, and execs `docker compose` with `COMPOSE_DISABLE_ENV_FILE=true` (scripts/docker.mjs:448-451, scripts/docker.mjs:453-470).

`build-dockerfile.sh` builds `local-triggerdotdev:latest` from `docker/Dockerfile`, extracts `/triggerdotdev` via a temp container, and opens it in VS Code (scripts/build-dockerfile.sh:198-210):

```bash
docker build -t local-triggerdotdev:latest -f docker/Dockerfile .
container=$(docker create "$image")
docker cp "$container:$src" "$dst"
docker rm "$container"
```

`start-prometheus.sh` runs Prometheus against `./.configs/prometheus.yml` with storage at `/tmp/prom-data` (scripts/start-prometheus.sh:1667):

```bash
prometheus --config.file=./.configs/prometheus.yml --storage.tsdb.path=/tmp/prom-data
```

`retry-prisma-generate.mjs` retries `prisma generate` up to `MAX_ATTEMPTS = 5` with `BASE_DELAY_MS = 500` on transient `EPERM|EBUSY|EACCES` contention from two Prisma clients sharing one pnpm-store engine binary (scripts/retry-prisma-generate.mjs:1510-1523):

```js
const MAX_ATTEMPTS = 5;
const BASE_DELAY_MS = 500;
const TRANSIENT = /\b(EPERM|EBUSY|EACCES)\b|operation not permitted|resource busy or locked|being used by another process/i;
```

`update-e2e-package.sh` pins `pnpm@8.15.5` and `yarn@4.2.2` via corepack, wipes `**/node_modules`, and runs `npm install` only when `package-lock.json` exists (scripts/update-e2e-package.sh:1774-1785).

## Release pipeline
Covers `enhance-release-pr.mjs`, `generate-github-release.mjs`, `bump-helm-chart.mjs`, `stamp-preview-version.mjs`, `updateVersion.ts`, `publish-prerelease.sh`, `cleanup-server-changes.mjs` (scripts/enhance-release-pr.mjs:476, scripts/generate-github-release.mjs:842, scripts/bump-helm-chart.mjs:213, scripts/stamp-preview-version.mjs:1565, scripts/updateVersion.ts:1788, scripts/publish-prerelease.sh:1120, scripts/cleanup-server-changes.mjs:387).

`enhance-release-pr.mjs` usage (scripts/enhance-release-pr.mjs:493-496):

```
CHANGESET_PR_BODY="..." node scripts/enhance-release-pr.mjs <version>
echo "$PR_BODY" | node scripts/enhance-release-pr.mjs <version>
```

It requires `<version>` as `process.argv[2]` (scripts/enhance-release-pr.mjs:502-506), groups raw body lines into top-level `- `/`* ` items preserving indented continuations and fenced blocks, skips `Updated dependencies` and standalone dep-bump lines matching `` `@trigger.dev/<pkg>@<ver>` ``, dedupes by normalized full text, and categorizes `fix`/`feature`/`improvement`/`breaking` off the head line (scripts/enhance-release-pr.mjs:532-603):

```js
const depBumpPattern = /^`?(?:@trigger\.dev\/[\w-]+|trigger\.dev)@[\w.+-]+`?$/;
const isTopLevelBullet = /^[-*]\s+/.test(line);
if (headLine.startsWith("Updated dependencies")) continue;
```

Server changes combine live `.server-changes/*.md` files with deleted ones recovered from the release-branch diff (`merge-base` of `SERVER_CHANGES_BASE_REF` default `origin/main` and `SERVER_CHANGES_RELEASE_REF` default `origin/changeset-release/main`), deduped by filename with live winning, and PR numbers resolved via `git log --diff-filter=A` plus the GitHub commits/pulls API (scripts/enhance-release-pr.mjs:693-714, scripts/enhance-release-pr.mjs:741-756, scripts/enhance-release-pr.mjs:621-659). Entries render re-indented under `- ` bullets (scripts/enhance-release-pr.mjs:804-806). File has 453 lines and is truncated in this chunk after the breaking-changes formatter; version/summary/server-section output details beyond that point are not covered (20-scripts.md:839).

`generate-github-release.mjs` usage (scripts/generate-github-release.mjs:850-851):

```
node scripts/generate-github-release.mjs <version>
```

It reads the enhanced PR body from `RELEASE_PR_BODY` or stdin, strips the `# trigger.dev vX.Y.Z` title and `## Summary` section, stops before `<details>`, and collects from the first `## ` heading (scripts/generate-github-release.mjs:885-929). It refuses an empty What's changed on stable (non-hyphen) versions (scripts/generate-github-release.mjs:1091-1099):

```js
const isPrerelease = version.includes("-");
if (!changesContent && !isPrerelease) {
  console.error(`Error: no "What's changed" content could be resolved for v${version}. ...`);
  process.exit(1);
}
```

Release body emits `## Upgrade` with `npx/pnpm/yarn/bunx trigger.dev@latest update`, a `ghcr.io/triggerdotdev/trigger.dev:v<version>` image link, `## Release notes` changelog URL, `## What's changed`, `## All packages: v<version>`, `## Contributors`, and a `compare/v<prev>...v<version>` link; contributors come from `git log v<prev>...HEAD --format="%aN|%aE"`, packages from non-private `packages/*/package.json` (scripts/generate-github-release.mjs:1010-1072, scripts/generate-github-release.mjs:933-989).

`bump-helm-chart.mjs` copies `version` from `packages/cli-v3/package.json` into `hosting/k8s/helm/Chart.yaml` as `version: <v>` and `appVersion: v<v>`, exiting 1 when keys are missing and no-op-ing when already in sync (scripts/bump-helm-chart.mjs:218-246):

```js
const VERSION_SOURCE = "packages/cli-v3/package.json";
const CHART_PATH = "hosting/k8s/helm/Chart.yaml";
const desiredVersion = `version: ${version}`;
const desiredAppVersion = `appVersion: v${version}`;
```

`stamp-preview-version.mjs` resolves the SHA from argv, `GITHUB_SHA`, or `git rev-parse HEAD`, stamps `0.0.0-preview-<7-char-sha>`, and relaxes sibling `workspace:` ranges (scripts/stamp-preview-version.mjs:1610-1623, scripts/stamp-preview-version.mjs:1640-1654):

```js
const sha = resolveSha().slice(0, 7);
const previewVersion = `0.0.0-preview-${sha}`;
json.version = previewVersion;
deps[name] = "workspace:*";
```

It runs before build so `updateVersion.ts` bakes the preview version into the runtime `VERSION` constant (scripts/stamp-preview-version.mjs:1583-1586).

`updateVersion.ts` reads the cwd `package.json` version and replaces `0.0.0` in `dist/esm/version.js` and `dist/commonjs/version.js` (scripts/updateVersion.ts:1800-1811, scripts/updateVersion.ts:1818-1824):

```ts
const updatedContents = fileContents.replace("0.0.0", version);
```

`publish-prerelease.sh` defaults the snapshot tag to `v4-prerelease`, aborts on dirty `git status`, runs `changeset version --snapshot`, pauses for manual edits, rebuilds `@trigger.dev/*` plus `trigger.dev`, then `changeset publish --no-git-tag --snapshot`, resetting the stage on abort or success (scripts/publish-prerelease.sh:1128-1182).

`cleanup-server-changes.mjs` deletes every `.md` in `.server-changes/` except `README.md` (scripts/cleanup-server-changes.mjs:392-400):

```js
const DIR = ".server-changes";
const KEEP = new Set(["README.md"]);
if (!file.endsWith(".md") || KEEP.has(file)) continue;
```

## SDK docs bundling and worker unpacking
Covers `bundleSdkDocs.ts`, `unpack-worker.js` (scripts/bundleSdkDocs.ts:249, scripts/unpack-worker.js:1670).

`bundleSdkDocs.ts` runs from the SDK build (`process.cwd()` is `packages/trigger-sdk`), walks `docs/docs.json` navigation dropdowns for `DROPDOWN = "Documentation"`, recursively collects `groups`/`pages`, and copies each `<rel>.mdx` preserving nav-relative layout (scripts/bundleSdkDocs.ts:269-301):

```ts
const packageDir = process.cwd();
const repoRoot = path.resolve(packageDir, "..", "..");
const docsRoot = path.join(repoRoot, "docs");
const outDir = path.join(packageDir, "docs");
const DROPDOWN = "Documentation";
```

Guards: skip (not fail) when `docs/` is absent in pruned Docker builds; throw when the dropdown is missing, when the manifest is empty, or when zero files were copied; reject nav paths with `\`, absolute forms, or `..` traversal; warn-and-skip nav entries with no `.mdx` on disk; `rm -rf` the output dir first so removed pages do not linger (scripts/bundleSdkDocs.ts:310-378).

`unpack-worker.js` takes `<json-file-path> <destination-directory>`, reads element `[0]`, base64-decodes and `zlib.inflateSync`s each `metadata.sourceFiles[].contents`, and writes under `<destDir>/<id>/` (scripts/unpack-worker.js:1678-1701, scripts/unpack-worker.js:1735-1755):

```js
function decompressContent(base64Encoded) {
  const compressedData = Buffer.from(base64Encoded, "base64");
  const decompressedData = zlib.inflateSync(compressedData);
  return decompressedData.toString();
}
```

Path guards require `id` to be a single non-empty component (not `.`, `..`, no `/`, `\`, `\0`) and reject any resolved `file.filePath` escaping `extractionRoot` (scripts/unpack-worker.js:1707-1745).

**Covers:** `scripts/batch-concurrency-cleaner.sh`, `scripts/build-dockerfile.sh`, `scripts/bump-helm-chart.mjs`, `scripts/bundleSdkDocs.ts`, `scripts/cleanup-server-changes.mjs`, `scripts/docker.mjs`, `scripts/enhance-release-pr.mjs` (truncated), `scripts/generate-github-release.mjs`, `scripts/publish-prerelease.sh`, `scripts/recover-stuck-runs.ts` (truncated), `scripts/retry-prisma-generate.mjs`, `scripts/stamp-preview-version.mjs`, `scripts/start-prometheus.sh`, `scripts/unpack-worker.js`, `scripts/update-e2e-package.sh`, `scripts/updateVersion.ts`
