> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: openai/openai-agents-js

## Claims vs. evidence

- Claim: "lightweight yet powerful provider-agnostic framework" (digest §1). Evidence partly supports it: core engine is provider-neutral (`agents-core`), with separate OpenAI transport (`agents-openai`), AI-SDK adapters and third-party model wiring in examples. But facade `@openai/agents` installs `OpenAIProvider` plus OpenAI tracing exporter by default, so the out-of-box path is OpenAI-centric.
- Claim: full multi-agent lifecycle (agents, handoffs, guardrails, sessions, tracing, HITL, MCP). Evidence is strong: guides cover `Runner.run()` loop, `maxTurns`, streaming, sessions, `RunState` approve/reject resume, guardrail tripwires, MCP stdio/SSE/streamable-HTTP plus hosted MCP, and tracing spans — all mirrored in runnable examples and two integration-test profiles (core + capabilities).
- Claim: broad runtime support (Node 22+, Deno, Bun, experimental Workers). Evidence is unusually thorough: dedicated integration fixtures per runtime with isolated caches, ALS propagation checks, Workers `nodejs_compat` routes, Vite browser and React Native bundle checks, plus zod3/zod4 and openai-client-type matrices.
- Claim: production-grade voice/realtime. Evidence is mixed: `RealtimeAgent`/`RealtimeSession` with WebRTC/WebSocket/SIP plus Twilio/Cloudflare transports and token-server demos exist, but realtime config deliberately omits text-run fields (`model`, `handoffs`, `modelSettings`, `outputType`), signalling a parallel, less expressive stack.
- Claim: disciplined engineering process. Evidence is very strong: released API-contract baseline (`v0.14.3`) with source/dist/package checks, changeset-gated releases, CodeQL zero-findings gate, stdio guards, review-profile concurrency tooling, and 17 `.agents/references` boundary contracts.
- Claim: examples prove every feature composes. Evidence supports breadth over depth: `agent-patterns`, `basic`, `customer-service`, `research-bot`, `tools`, `mcp`, `sandbox`, realtime/UI demos each run via `pnpm` scripts, but HITL-server and token-server demos are CLI simulations and gated live paths (storage mounts, React Native WebRTC) are opt-in.
- Sceptical read: the strongest evidence is about repo hygiene (contracts, fixtures, docs builds), not agent quality — no eval scores, latency/cost curves, or guardrail false-positive rates appear in the digest/wiki material.

## Genuinely new vs. repackaged

- Genuinely useful: the five-package split (facade / core / openai / realtime / extensions) with seven facade subpaths and per-platform `_shims`; explicit state-ownership table (history replay vs `Session` vs `conversationId` vs `previousResponseId` vs `RunState`); `RunState.fromString` approval serialize-resume; tool-identity layers (declared/namespace/qualified/model-visible/call-ID); sandboxed `SandboxAgent` with manifest, capabilities, permissions, snapshots, and local/Docker/hosted clients.
- Repackaged: agents-as-tools, handoffs triage, planner→parallel-search→writer pipelines, guardrails-as-tripwires, and tracing processors are standard orchestration idioms, here given clean TypeScript names (`withTrace`, `handoff()`, `defineInputGuardrail`) rather than new semantics.
- Process, not product, is the differentiator: managed Verdaccio integration pipeline, API-contract promotion, `test.yml` classifier-as-test, changeset-validation skill returning `{ok, errors, warnings, required_bump}`, and pre-commit Prettier/ESLint/trufflehog chain. Most agent frameworks ship demos; few pin their public surface this rigorously.
- Sandbox and extensions lean on repackaging too: hosted backends (Blaxel, Daytona, E2B, Modal, Runloop, Vercel, Cloudflare) and AI-SDK UI stream helpers (`createAiSdkUiMessageStreamResponse`) are adapters over existing vendors, not a new execution model.
- What feels borrowed from Python: triage agents, `Runner` turns, sessions-as-storage, and tracing processor hooks mirror the OpenAI Agents Python design; the JS contribution is runtime shims, packaging, and TS typing rather than orchestration theory.
- What is genuinely JS-native: dual `.js`/`.mjs` builds, `_shims` per platform (node/browser/workerd/react-native), Vite/Expo/Next.js examples, and Twilio/Cloudflare realtime transports shaped by the JS deployment landscape.

## Weaknesses and blind spots

- OpenAI gravity: defaults (`gpt-5.6-luna`, Responses API, OpenAI tracing exporter), hosted tools (`web_search`, `file_search`, `code_interpreter`), and `OpenAIConversationsSession` make non-OpenAI use a second-class, adapter-mediated path despite "provider-agnostic" branding.
- Realtime/text divergence: separate `RealtimeAgentConfiguration` without handoffs, model settings, or output types risks duplicated logic for teams needing both chat and voice on one graph.
- Operational weight: Node 22 minimum, `zod ^4` peer, pnpm workspace, dual ESM/CJS build, Verdaccio-based integration, Docker+FUSE-gated storage tests, and emulator-gated React Native live tests raise the bar for small teams.
- Local-sandbox honesty gap: `UnixLocalSandboxClient` offers no OS isolation and Windows falls back to Docker/hosted — the docs admit it, but copy-paste quickstarts invite unsafe local use.
- Evidence limits: digest/wiki describe contracts, guides, and fixtures, not benchmarks, cost/latency data, failure-rate statistics, or long-horizon evals; hosted multi-agent (`gpt-5.6-sol`) needs beta access and DeepWiki MCP defaults point at an external URL, so reproducibility depends on access and network.
- Single-vendor maintenance: `CODEOWNERS` is one team (`@openai/sdks-team`), five packages version in a fixed group, and the lone `patches/` entry (Prisma better-sqlite3 `ROLLBACK`/`BEGIN IMMEDIATE` fix) shows how far down the dependency stack this repo must reach to keep its memory/prisma examples green.
- Fixed-group versioning cost: all five `@openai/agents*` packages bump together, so a realtime audio fix or extensions auth tweak forces a core version churn downstream consumers must absorb.
- Zod and model churn exposure: `zod ^4` peer plus `gpt-5.6`/`gpt-5.6-luna` defaults and `0.Y.Z` (minor = breaking) policy mean upgrades are routine breakage points, only partly cushioned by zod3/zod4 fixtures.
- Docs scale risk: six TypeDoc plugin instances, per-package API references, and ja/ko/zh mirrors with canonical heading IDs are impressive but multiply build failure modes; generated docs are git-ignored, so local builds can drift from published pages.

## Applicability

- Good fit: TypeScript teams building tool-calling assistants, triage/handoff bots, research pipelines, MCP-augmented agents, sandboxed coding/file tasks, browser voice demos, and Next.js/AI-SDK chat UIs — the examples map almost 1:1 to those shapes.
- Poor fit: Python-first stacks, offline/air-gapped deployments, strict multi-cloud neutrality, or minimal-dependency CLIs where a single-file function-calling loop would do.
- **Relevance to my work**
  - AI/ML engineering: borrow the runner loop (`call model → handoff | tool calls | final output`), `maxTurns`/retry/abort controls, structured-output schemas, `ScriptedModel` test doubles, and API-contract promotion as a template for pinning our own agent SDK surface.
  - Agentic systems: reuse handoff vs. agents-as-tools decision table, HITL approve/reject via serialized `RunState`, session backends (`MemorySession`, file, Prisma, Conversations API), and tracing with sensitive-data redaction (`traceIncludeSensitiveData: false`) for our multi-agent factories.
  - Elisity data platform: sandbox manifest/capability/permission model plus snapshot/memory stores is a direct pattern for scoped data-agent workdirs; MCP filesystem/hosted-MCP approval flows map to governed connector access; storage-mount (Azurite/MinIO via rclone) and conversation-session persistence inform how we isolate datasets per run without leaking credentials.

## What this changes

- Raises the bar for what "documented" means: Starlight guides plus TypeDoc-per-package plus translated locales plus `examples/docs` compilable snippets plus heading-anchor stability is a system, not a README.
- Makes API stability testable: versioned contract JSON with integrity hashes, source-vs-dist checks, and changeset bump policy (`patch` default, `minor` for workflow breaks) is portable to any internal agent platform.
- Confirms the center of gravity stays text agents: sandbox and realtime are valuable satellites, but orchestration, guardrails, sessions, and tracing maturity all cluster around `Runner.run()`.
- Suggests voice and sandbox should be consumed via extensions/subpaths, not the root facade — root hides sandbox symbols deliberately, and realtime lives under its own namespace.
- Reframes build-vs-buy for agent infra: the integration-test matrix (Bun/Deno/Workers/Vite/Native) and `.agents` skills argue that owning the verification harness matters more than owning the runner.
- Does not change the need for domain evals: tracing, approvals, and snapshots make failures debuggable, but they do not define correctness for data-platform tasks — that still needs separate golden sets.

## Verdict

- Use it when you are already in TypeScript on Node 22+, accept OpenAI as default provider, and want tested handoffs, HITL, sessions, MCP, and tracing without assembling them yourself.
- Do not adopt it as a neutral multi-cloud standard: the provider-neutral core is real but the defaults, hosted tools, sessions, and tracing exporter pull back toward OpenAI.
- For our agentic-factory work, the highest-value takeaway is process and patterns (contracts, references, integration profiles, state-ownership), even if we reimplement the runtime elsewhere.
- Trial scope: one TypeScript pilot (triage + tools + sessions + tracing) with API-contract pinning; revisit only after measuring lock-in and upgrade cost.
- Overall call for a JS/TS agent effort with Elisity scope: **trial**
