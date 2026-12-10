> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** Trigger.dev is the open-source platform for building AI workflows and agents in TypeScript with durable, long-running tasks with retries, queues, observability, and elastic scaling (chunks/01-overview.md:27).
## Key points
- Trigger.dev is the open-source platform for building AI workflows in TypeScript, described as long-running tasks with retries, queues, observability, and elastic scaling (chunks/01-overview.md:27).
- It is positioned as the platform for building AI agents using existing frameworks, services, and LLMs, deployed to Trigger.dev to get durable long-running tasks with retries, queues, observability, and elastic scaling out of the box (chunks/01-overview.md:33).
- Tasks execute with no timeouts, unlike AWS Lambda, Vercel, and other serverless platforms, and handle resource-heavy tasks without timeouts (chunks/01-overview.md:35, chunks/01-overview.md:52).
- Durability is provided by durable tasks, retries, queues and idempotency, plus automatic retry on uncaught error, checkpoint-based resume, and atomic versioning that does not affect running tasks (chunks/01-overview.md:37, chunks/01-overview.md:65, chunks/01-overview.md:66, chunks/01-overview.md:67).
- Tasks allow runtime freedom via system packages and build extensions to run browsers, Python scripts, FFmpeg, and more (chunks/01-overview.md:39, chunks/01-overview.md:55).
- Human-in-the-loop is supported by programmatically pausing tasks until a human can approve, reject, or give feedback, including Waitpoints at decision points and `wait` pauses for a specified duration (chunks/01-overview.md:41, chunks/01-overview.md:59, chunks/01-overview.md:61).
- Realtime and frontend integration are provided by subscribing to runs or streaming AI responses, Trigger-Realtime run updates with LLM streaming support, React hooks, run metadata, tags, and bulk actions on runs (chunks/01-overview.md:43, chunks/01-overview.md:54, chunks/01-overview.md:56, chunks/01-overview.md:71, chunks/01-overview.md:72, chunks/01-overview.md:73).
- Every run has full tracing and logs with a full trace view of every task run, plus error alerts / real-time failure and deployment notifications (chunks/01-overview.md:45, chunks/01-overview.md:69, chunks/01-overview.md:70, chunks/01-overview.md:74, chunks/01-overview.md:111, chunks/01-overview.md:113).
---
## Platform model
Trigger.dev is the open-source platform for building AI workflows in TypeScript with long-running tasks with retries, queues, observability, and elastic scaling (chunks/01-overview.md:27). AI agents are built with familiar frameworks, services, and LLMs, deployed to Trigger.dev, and get durable, long-running tasks with retries, queues, observability, and elastic scaling out of the box (chunks/01-overview.md:33). There is no infrastructure to manage: tasks automatically scale and connect to cloud via the SDK, with auto-scaling infrastructure that eliminates timeouts and server management, or the instance can be self-hosted (chunks/01-overview.md:64, chunks/01-overview.md:101).
## Capabilities
| Capability | Claim in source |
|---|---|
| Long-running without timeouts | Execute tasks with absolutely no timeouts, unlike AWS Lambda, Vercel, and other serverless platforms (chunks/01-overview.md:35) |
| Durability, retries and queues | Durable tasks, retries, queues and idempotency (chunks/01-overview.md:37); automatic retry on uncaught error (chunks/01-overview.md:65); checkpointing makes tasks inherently durable (chunks/01-overview.md:66) |
| Runtime freedom | Customize deployed tasks with system packages – run browsers, Python scripts, FFmpeg and more (chunks/01-overview.md:39); build extensions hook into the build system for the same (chunks/01-overview.md:55) |
| Human-in-the-loop | Programmatically pause tasks until a human can approve, reject or give feedback (chunks/01-overview.md:41); Waitpoints add judgment at decision points without disrupting workflow (chunks/01-overview.md:61) |
| Realtime and streaming | Move background jobs to the foreground by subscribing to runs or streaming AI responses (chunks/01-overview.md:43); Trigger, subscribe to, and get real-time updates for runs, with LLM streaming support (chunks/01-overview.md:54) |
| Observability | Each run has full tracing and logs; configure error alerts (chunks/01-overview.md:45); comprehensive logging/tracing and monitoring tooling (chunks/01-overview.md:69, chunks/01-overview.md:70); real-time alerts for run failures and deployments (chunks/01-overview.md:74) |
## Defining tasks
Tasks are created where they belong: in the codebase, with version control, localhost, test and review as usual (chunks/01-overview.md:80). The SDK entry is the JavaScript and TypeScript SDK for building background tasks with familiar programming models (chunks/01-overview.md:51). Verbatim example (chunks/01-overview.md:82, chunks/01-overview.md:83, chunks/01-overview.md:84, chunks/01-overview.md:85, chunks/01-overview.md:86, chunks/01-overview.md:87, chunks/01-overview.md:88, chunks/01-overview.md:89, chunks/01-overview.md:90, chunks/01-overview.md:91, chunks/01-overview.md:92, chunks/01-overview.md:93, chunks/01-overview.md:94, chunks/01-overview.md:95):
```ts
import { task } from "@trigger.dev/sdk";

//1. You need to export each task
export const helloWorld = task({
  //2. Use a unique id for each task
  id: "hello-world",
  //3. The run function is the main function of the task
  run: async (payload: { message: string }) => {
    //4. You can write code that runs for a long time here, there are no timeouts
    console.log(payload.message);
  },
});
```
Exact parameter names in the example are `id`, `run`, and `payload` with `payload: { message: string }` (chunks/01-overview.md:88, chunks/01-overview.md:90). Task-related options named in the feature list are `batchTrigger()` with custom payloads and options for multiple runs, precise data schemas with runtime payload validation via `schemaTask`, `wait` pauses for a specified duration, durable cron schedules up to a year, preview branches for isolated test environments integrating with Vercel and git, concurrency/queue rules, `DEV`/`PREVIEW`/`STAGING`/`PROD` environments, machine sizing by vCPUs and RAM, up to ten tags per run, and run metadata that updates as the run progresses (chunks/01-overview.md:53, chunks/01-overview.md:57, chunks/01-overview.md:58, chunks/01-overview.md:59, chunks/01-overview.md:60, chunks/01-overview.md:62, chunks/01-overview.md:63, chunks/01-overview.md:68, chunks/01-overview.md:71, chunks/01-overview.md:72).
## Deployment, environments, and run visibility
Deployment uses the SDK to write tasks in the codebase with no infrastructure to manage; tasks automatically scale and connect to cloud, or the platform can be self-hosted (chunks/01-overview.md:101). Supported environments are `Development`, `Staging`, `Preview`, and `Production`, allowing testing before production deployment (chunks/01-overview.md:107). Run visibility is a full trace view of every task in every run to show exactly what happened at every step (chunks/01-overview.md:111, chunks/01-overview.md:113).
## Getting started, self-hosting, and contribution
The quickest start is to create an account and project in the web app at `cloud.trigger.dev` and follow the onboarding to build and deploy the first task in minutes (chunks/01-overview.md:121). Useful links named are Quick start, How it works, and Guides and examples (chunks/01-overview.md:127, chunks/01-overview.md:128, chunks/01-overview.md:129). Self-hosting follows the self-hosting guides, with a Docker Compose guide and a Kubernetes Helm-chart guide (chunks/01-overview.md:135, chunks/01-overview.md:137, chunks/01-overview.md:138). Support is via the official Discord server including a dedicated self-hosting channel (chunks/01-overview.md:144). Local setup and open-source contribution follow `./CONTRIBUTING.md` (chunks/01-overview.md:150). The chunk notes no truncated files, so no file contents are omitted by truncation.
## Top-level layout
The chunk lists these macro components at the repository root (chunks/01-overview.md:152, chunks/01-overview.md:153, chunks/01-overview.md:154, chunks/01-overview.md:155, chunks/01-overview.md:156, chunks/01-overview.md:157, chunks/01-overview.md:158, chunks/01-overview.md:159, chunks/01-overview.md:160, chunks/01-overview.md:161, chunks/01-overview.md:162, chunks/01-overview.md:163, chunks/01-overview.md:164, chunks/01-overview.md:165, chunks/01-overview.md:166, chunks/01-overview.md:167, chunks/01-overview.md:168, chunks/01-overview.md:169, chunks/01-overview.md:170, chunks/01-overview.md:171, chunks/01-overview.md:172, chunks/01-overview.md:173, chunks/01-overview.md:174, chunks/01-overview.md:175):
`.changeset/`, `.claude/`, `.configs/`, `.cursor/`, `.github/`, `.server-changes/`, `.zed/`, `ai/`, `apps/`, `base-images/`, `docker/`, `docs/`, `hosting/`, `internal-packages/`, `oxlint-plugins/`, `packages/`, `patches/`, `rules/`, `scripts/`, `tests/`, `top-level-files/`
**Covers:** README project definition and feature/task model (chunks/01-overview.md:5, chunks/01-overview.md:25, chunks/01-overview.md:31, chunks/01-overview.md:49, chunks/01-overview.md:78); deployment, environments, and run trace view (chunks/01-overview.md:99, chunks/01-overview.md:105, chunks/01-overview.md:111); getting started, self-hosting, support, and development pointers (chunks/01-overview.md:119, chunks/01-overview.md:133, chunks/01-overview.md:142, chunks/01-overview.md:148); top-level macro-component layout (chunks/01-overview.md:152)
