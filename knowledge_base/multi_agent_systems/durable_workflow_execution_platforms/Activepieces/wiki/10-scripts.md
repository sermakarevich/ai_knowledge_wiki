[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scripts
**In one sentence:** The `scripts/` directory provides two local-dev helpers — a chat-run log reconstructor and a privileged Docker runner for sandbox/SSRF e2e tests.
## Key points
- `scripts/chat-logs.mjs` reconstructs a chat run end-to-end from the local evlog filesystem drain (`scripts/chat-logs.mjs:10`, `scripts/chat-logs.mjs:16`).
- It takes `conversationId` as required argv and optional `runId`, exiting with usage when missing (`scripts/chat-logs.mjs:23`, `scripts/chat-logs.mjs:25-28`).
- It reads `.evlog/logs/*.jsonl` written when `LOG_FILE=true / AP_LOG_FILE=true`, filtering lines by `conversation.id` and optionally `run.id` (`scripts/chat-logs.mjs:16`, `scripts/chat-logs.mjs:53-55`).
- It merges api + worker + web (`source:"client"`) events, sorts them by `timestamp`, and prints a unified timeline (`scripts/chat-logs.mjs:17-18`, `scripts/chat-logs.mjs:59`).
- It normalizes `source === 'client'` to service label `web`, strips the `activepieces-` prefix, and hides reserved keys while dumping the rest as JSON (`scripts/chat-logs.mjs:61`, `scripts/chat-logs.mjs:66-72`).
- `scripts/run-sandbox-e2e.sh` builds and runs the privileged sandbox/SSRF integration test container and requires a local Docker daemon (`scripts/run-sandbox-e2e.sh:3-4`, `scripts/run-sandbox-e2e.sh:8-11`).
- It builds image `activepieces-sandbox-e2e:local` from `packages/server/worker/test/e2e/Dockerfile` then `exec docker run --rm --privileged --network bridge` with `E2E_LOG_LEVEL` (`scripts/run-sandbox-e2e.sh:13-15`, `scripts/run-sandbox-e2e.sh:17-18`, `scripts/run-sandbox-e2e.sh:23-27`).
---
## Chat log reconstructor (`scripts/chat-logs.mjs`)
Reconstructs a chat run end-to-end from `.evlog/logs/*.jsonl` (verbatim header, `scripts/chat-logs.mjs:10-18`):

```js
// Reconstruct a chat run end-to-end from the local evlog filesystem drain.
//
// Usage:
//   node scripts/chat-logs.mjs <conversationId> [runId]
//   npm run chat:logs -- <conversationId> [runId]
//
// Reads .evlog/logs/*.jsonl (written when LOG_FILE=true / AP_LOG_FILE=true),
// merges api + worker + web (source:"client") events for the conversation,
// sorts by timestamp, and prints a unified timeline.
```

Exact parameters and filtering (`scripts/chat-logs.mjs:23-28`, `scripts/chat-logs.mjs:53-55`):

```js
const [, , conversationId, runId] = process.argv
if (!conversationId) {
    console.error('Usage: node scripts/chat-logs.mjs <conversationId> [runId]')
    process.exit(1)
}
if (event?.conversation?.id !== conversationId) continue
if (runId && event?.run?.id !== runId) continue
```

| Input / env | Meaning |
|---|---|
| `conversationId` (argv 1, required) | Conversation to reconstruct; missing value prints usage and `process.exit(1)` |
| `runId` (argv 2, optional) | Further narrows events to `event.run.id` |
| `LOG_FILE=true / AP_LOG_FILE=true` | Must have been set to produce `.evlog/logs/*.jsonl` |
| `.evlog/logs` (`join(process.cwd(), '.evlog', 'logs')`) | Log directory scanned for `*.jsonl` files |

Timeline rendering (`scripts/chat-logs.mjs:59-73`):

```js
events.sort((a, b) => String(a.timestamp).localeCompare(String(b.timestamp)))
const RESERVED = new Set(['timestamp', 'level', 'service', 'source', 'msg', 'conversation', 'run'])
const service = (event.source === 'client' ? 'web' : (event.service ?? 'unknown')).replace('activepieces-', '')
console.log(`${ts} [${service.padEnd(7)}] ${level} ${event.msg ?? ''}${extra}`)
console.error(`\n${events.length} events for conversation ${conversationId}${runId ? ` run ${runId}` : ''}`)
```

Malformed JSON lines are skipped, empty lines are skipped, and a missing log directory prints a hint to run with `LOG_FILE=true / AP_LOG_FILE=true` and trigger a chat turn first (`scripts/chat-logs.mjs:36-39`, `scripts/chat-logs.mjs:45-51`).

## Sandbox e2e runner (`scripts/run-sandbox-e2e.sh`)
Builds and runs the privileged sandbox/SSRF integration test container (`scripts/run-sandbox-e2e.sh:3-4`):

```bash
set -euo pipefail
if ! command -v docker >/dev/null 2>&1; then
    echo "docker is required to run the sandbox e2e suite. Install Docker Desktop or similar." >&2
    exit 1
fi
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DOCKERFILE="$ROOT/packages/server/worker/test/e2e/Dockerfile"
IMAGE="activepieces-sandbox-e2e:local"
echo "=> Building image $IMAGE"
docker build -f "$DOCKERFILE" -t "$IMAGE" "$ROOT"
```

Privileged run with capability rationale (`scripts/run-sandbox-e2e.sh:20-27`):

```bash
# --privileged is required because isolate needs CAP_SYS_ADMIN for mount namespaces
# and iptables-lockdown needs CAP_NET_ADMIN. We drop other ambient bits by default.
exec docker run --rm \
    --privileged \
    --network bridge \
    -e E2E_LOG_LEVEL="${E2E_LOG_LEVEL:-warn}" \
    "$IMAGE" "$@"
```

| Config / flag | Value / meaning |
|---|---|
| `docker` | Required; script exits 1 when no Docker daemon/CLI is found |
| `DOCKERFILE` | `$ROOT/packages/server/worker/test/e2e/Dockerfile` |
| `IMAGE` | `activepieces-sandbox-e2e:local` |
| `--privileged` | Required for `isolate` (`CAP_SYS_ADMIN`, mount namespaces) and `iptables-lockdown` (`CAP_NET_ADMIN`) |
| `--network bridge` | Fixed Docker network for the test container |
| `E2E_LOG_LEVEL` (default `warn`) | Passed through as `-e E2E_LOG_LEVEL` |
| `"$@"` | Extra CLI args forwarded to the container command |

**Covers:** `scripts/chat-logs.mjs`, `scripts/run-sandbox-e2e.sh`
