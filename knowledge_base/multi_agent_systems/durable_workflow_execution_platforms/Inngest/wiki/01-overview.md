> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Inngest is a durable-functions platform that replaces queues, state management, and scheduling so developers write reliable step functions without touching infrastructure (README.md:14).
## Key points
- Inngest's durable functions replace queues, state management, and scheduling to let developers write reliable step functions faster without touching infrastructure (README.md:14).
- The standard workflow is: write functions with language SDKs, run the Dev Server locally, deploy to own infrastructure, sync via Platform or self-hosted server, and receive HTTPS invocations on triggering events (README.md:16).
- An Inngest Function is composed of Triggers (events, cron, webhooks), Flow Control (concurrency, throttling, debouncing, rate limiting, prioritization), and Steps (retryable building blocks that can run for months) (README.md:26).
- Local development uses `npx inngest-cli@latest dev` and the dashboard at `http://localhost:8288`, with Next.js, Node.js, and Python quick-start guides (README.md:76).
- Experimental Cloud sandboxes bridge local dev to Cloud via `inngest login` + `inngest dev`, require a paid plan and default VPC, keep functions/events/runs local, and store IDs under `~/.config/inngest/dev-sandboxes` (README.md:90).
- Four language SDKs are supported: TypeScript/JavaScript (`inngest-js`), Python (`inngest-py`), Go (`inngestgo`), and Kotlin/Java (`inngest-kt`) (README.md:131).
- The self-hosted system is Event API → event stream → Runner → multi-tenant Queue → Executor → State store/database, fronted by GraphQL/REST API and Dashboard UI (README.md:148).
---
## Purpose and workflow
Inngest's stated purpose is durable functions that "replace queues, state management, and scheduling to enable any developer to write reliable step functions faster without touching infrastructure" (README.md:14). The documented lifecycle is (README.md:16):
1. Write durable functions using any of the language SDKs (README.md:16).
2. Run the Inngest Dev Server for a complete local development experience, with production parity (README.md:17).
3. Deploy functions to your own infrastructure (README.md:18).
4. Sync application functions with the Inngest Platform or a self-hosted Inngest server (README.md:19).
5. Inngest invokes functions securely via HTTPS whenever triggering events are received (README.md:20).
## Example function parts
An Inngest Function has three key parts providing retrying, scheduling, and coordination (README.md:26):
- Triggers — Events, Cron schedules or webhook events that trigger the function (README.md:28).
- Flow Control — how runs are enqueued and executed including concurrency, throttling, debouncing, rate limiting, and prioritization (README.md:29).
- Steps — fundamental building blocks turning functions into reliable workflows that can run for months and recover from failures (README.md:30).
Verbatim example from the chunk (README.md:34):
```typescript
export default inngest.createFunction(
  {
    id: "import-product-images",
    concurrency: {
      key: "event.data.userId",
      limit: 10
    }
  },
  { event: "shop/product.imported" },
  async ({ event, step }) => {
    // Here goes the business logic
    // By wrapping code in steps, each will be retried automatically on failure
    const s3Urls = await step.run("copy-images-to-s3", async () => {
      return copyAllImagesToS3(event.data.imageURLs);
    });
    // You can include numerous steps in your function
    await step.run("resize-images", async () => {
      await resizer.bulk({ urls: s3Urls, quality: 0.9, maxWidth: 1024 });
    })
  };
);
```
Exact parameter names in the example are `id`, `concurrency.key`, `concurrency.limit`, `event`, `event.data.userId`, `event.data.imageURLs`, `step.run`, `s3Urls`, `urls`, `quality`, `maxWidth` (README.md:34). The send side is verbatim (README.md:57):
```typescript
await inngest.send({
  name: "shop/product.imported",
  data: {
    userId: "01J8G44701QYGE0DH65PZM8DPM",
    imageURLs: [
      "https://useruploads.acme.com/q2345678/1094.jpg",
      "https://useruploads.acme.com/q2345678/1095.jpg"
    ],
  },
});
```
## Getting started and Dev Server
Run the Dev Server with the CLI (README.md:76):
```
npx inngest-cli@latest dev
```
Open the dashboard at `http://localhost:8288` (README.md:80), illustrated by `.github/assets/dashboard-screenshot-2024-09-23.png` (README.md:82). Follow the Next.js, Node.js, or Python quick-start guides (README.md:84).
## Cloud sandboxes in local development (experimental)
With a CLI and JavaScript SDK build that supports Cloud sandboxes, log in once then start the dev server from the project directory (README.md:90):
```sh
inngest login
inngest dev
```
Rules and config from the chunk (README.md:98):
| Item | Value / behavior |
|---|---|
| Environment selection | Select a single existing Cloud development environment during login (README.md:98) |
| Plan | Cloud sandboxes require a paid plan; other plans get a link-to-upgrade rejection (README.md:98) |
| Network | Environment needs a default VPC; branch-child environments without a VPC are not supported (README.md:100) |
| Deployed app | No deployed Cloud app is required (README.md:101) |
| Change environment | `inngest login --force` (README.md:102) |
| Usage | Use `inngest.sandboxes` normally, or `step.sandbox` with `sandboxMiddleware` (README.md:104) |
| Local app secrets | No sandbox token or signing key is needed in local application (README.md:105) |
| `INNGEST_DEV` | Set to dev-server URL if it differs from the default (README.md:106) |
| Traffic split | Only sandbox REST requests go to Cloud; functions, events, and runs stay local (README.md:107) |
| Credentials | Dev server uses saved CLI login and refreshes automatically; credentials remain in CLI OS credential store (README.md:108) |
| Headless | `inngest login --insecure-storage` explicitly opts into private plaintext storage (README.md:110) |
| Remote dev | Cloud sandbox routes only accept local connections; use a local port forward for remote development (README.md:111) |
| Billing/lifecycle | Real, billable resources; stopping the dev server does **not** destroy them; Sandboxes page supports pause, resume, explicit destroy (README.md:114) |
| ID persistence | Saved under `~/.config/inngest/dev-sandboxes` (or `INNGEST_CONFIG_DIR`) independently of `--persist`; restart from same project directory with same CLI environment to recover the list (README.md:117) |
| Failure handling | Bridge requires loopback access and dev server's own UI origin; no public tunnel or sandbox access to app localhost; after ambiguous connection failure inspect operation state before repeating — bridge does not retry (README.md:122) |
Resources created elsewhere remain accessible through the SDK or Cloud dashboard (README.md:120).
## SDKs
Supported SDKs listed verbatim (README.md:131):
| Language | Repo | Reference |
|---|---|---|
| TypeScript / JavaScript | `inngest-js` | TypeScript reference (README.md:131) |
| Python | `inngest-py` | Python reference (README.md:132) |
| Go | `inngestgo` | `pkg.go.dev/github.com/inngest/inngestgo` (README.md:133) |
| Kotlin / Java | `inngest-kt` | repo link only (README.md:134) |
## Project Architecture
Self-hosting is explained via a simplified architecture diagram at `.github/assets/architecture-2024-09-23.png` (README.md:140). Components (README.md:148):
| Component | Job |
|---|---|
| Event API | Receives events from SDKs via HTTP; authenticates via Event Keys; publishes payloads to internal event stream (README.md:148) |
| Event stream | Buffer between Event API and Runner (README.md:149) |
| Runner | Schedules new function runs (jobs) by event type, creates initial run state in State store, enqueues per flow-control config; resumes `waitForEvent`-paused functions on match; cancels runs matching `cancelOn`; writes ingested events for history/replay (README.md:150) |
| Queue | Multi-tenant aware, multi-tier queue for fairness, flow control (concurrency, throttling, prioritization, debouncing, rate limiting) and batching (README.md:155) |
| Executor | Executes functions from initial/step execution, writes incremental run state to State store, retries after failures (README.md:156) |
| State store (database) | Persists pending/ongoing run data including triggering event(s), step output and step errors (README.md:157) |
| Database | Persists system data and history including Apps, Functions, Events, Function run results (README.md:158) |
| API | GraphQL and REST APIs for programmatic access and management (README.md:159) |
| Dashboard UI | UI to manage apps, functions and view run history (README.md:160) |
Exact identifiers named in the chunk are `waitForEvent`, `cancelOn`, Event Keys, flow control, and batching (README.md:150).
## Self-hosting, community, and macro-component map
Self-hosting "is possible and easy to get started with" via the self-hosting docs guide (README.md:179). Community channels are Discord, GitHub discussion board, documentation, public roadmap, Twitter, and mailing list for release notes and updates (README.md:168). The chunk's macro-component directory list is verbatim (README.md:181):
`.devcontainer/`, `.github/`, `cmd/`, `docs/`, `internal/`, `npm/`, `pkg/`, `proto/`, `scripts/`, `tests/`, `tools/`, `ui/`, `vendor/`, `top-level-files/` (README.md:183). No truncated files are noted in this chunk.
**Covers:** `README.md`, `.github/assets/dashboard-screenshot-2024-09-23.png`, `.github/assets/architecture-2024-09-23.png`, top-level macro-component directories listed at README.md:183
