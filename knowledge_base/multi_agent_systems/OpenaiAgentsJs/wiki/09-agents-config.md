> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agents
**In one sentence:** The `.agents` tree stores long-lived SDK implementation contracts (`references/`) and contributor automation skills (`skills/`) that govern changes and reviews without replacing source, tests, or docs evidence.
## Key points
- `references/README.md` defines the directory as background-only maintainer contracts and requires verifying every claim against current source, tests, docs, and release boundary (`.agents/references/README.md:11-15`).
- The reference map assigns one owning document per boundary (public API, agent/run context, runner, items/streams, schema/Zod, conversation, sessions, RunState, tool identity/execution, MCP, model/provider, tracing, realtime x2, sandbox, extensions) (`.agents/references/README.md:27-45`).
- Maintenance rule keeps each rule in one owning reference, describes current architecture not bug chronology, and anchors to repository-relative source/test/doc paths (`.agents/references/README.md:49`).
- `changeset-validation` validates changesets against git diffs via `pnpm changeset:validate-prompt` and a shared `references/validation-prompt.md`, returning JSON `{ok, errors, warnings, required_bump}` (`.agents/skills/changeset-validation/SKILL.md:6-15`; `.agents/skills/changeset-validation/references/validation-prompt.md:4-9`).
- `code-change-verification` is the post-review final gate running install, build, type, lint, test, and format checks, with `scripts/run.sh` / `run.ps1` / `run.mjs` entry points (`.agents/skills/code-change-verification/SKILL.md:2-6,34-40`).
- `implementation-final-review` tiers changes as Lightweight / Ordinary / High risk and requires one (ordinary) or two (high-risk) independent reviewers plus fingerprint/packet protocol for high risk (`.agents/skills/implementation-final-review/SKILL.md:15-27,31-47`).
- `implementation-kickoff` runs implementation in a detached worktree from `origin/main`, keeps the diff uncommitted until final review/verification, then creates exactly one commit plus a `validate_handoff.py` check (`.agents/skills/implementation-kickoff/SKILL.md:5-11,28-55`).
- Skills never substitute for evidence: `docs-sync` maps topic/diff features to `docs/src/content/docs`, `maintainer-review` gates on demonstrated need, `sensitive-logging-audit` requires sentinel repro before fixing, and `runtime-behavior-probe` requires explicit approval before executing any probe (`.agents/skills/docs-sync/SKILL.md:7-18`; `.agents/skills/maintainer-review/SKILL.md:46-62`; `.agents/skills/sensitive-logging-audit/SKILL.md:22-32`; `.agents/skills/runtime-behavior-probe/SKILL.md:8-15`).
---
## References index
> `.agents/references/README.md` (42 lines)

Verbatim inclusion criteria:

> "Keep knowledge here only when it is SDK-specific, stable across multiple tasks or releases, easy to violate from one local path, and expensive to reconstruct repeatedly." (`.agents/references/README.md:21`)

Reference map (verbatim rows):

| Reference | Read before changing or reviewing |
| --- | --- |
| `public-api-package-and-runtime-boundaries.md` | Package exports, convenience re-exports, ESM/CJS/types, optional dependencies, import side effects, Node/browser/workerd shims |
| `agent-definition-and-run-context.md` | Agent configuration, cloning, dynamic instructions, enabled tools/handoffs, nested agent tools, context forks, usage |
| `runner-lifecycle.md` | Turns, guardrails, handoffs, interruption, cancellation, hooks, final output, streaming parity |
| `run-item-and-stream-lifecycle.md` | New item types, model output processing, stream events, result extraction, replay, persistence, custom data |
| `schema-and-zod-boundaries.md` | Function-tool schemas, structured outputs, strict conversion, Zod v3/v4, provider schema conversion |
| `conversation-state-ownership.md` | Explicit replay, `conversationId`, `previousResponseId`, filtering, continuation, compaction, retries, resume |
| `session-persistence.md` | Session callbacks, stored input, history mutation, per-turn writes, rollback, compaction replacement |
| `runstate-schema-and-resume.md` | Serialized state, schema versions, approvals, agent/tool reconstruction, traces, interrupted-run resume |
| `tool-identity-and-routing.md` | Names, namespaces, lookup, call IDs, approvals, collisions, deferred tools, MCP names, trace labels |
| `tool-execution-and-approval-lifecycle.md` | Planning, approval, guardrails, concurrency, aborts, timeouts, hooks, failure conversion, tool-choice reset |
| `mcp-transport-cache-and-shims.md` | Local MCP connections, stdio/SSE/streamable HTTP, requests, cache/filtering, retries, cancellation, cleanup |
| `model-provider-and-conversion-boundaries.md` | Model resolution, settings merge, Responses/Chat Completions, provider data, raw events, retries, WebSocket Responses |
| `tracing-and-runtime-context.md` | Trace/span context, processors, export, flush, shutdown, resume, runtime storage, usage, sensitive data |
| `realtime-session-lifecycle.md` | Realtime agent/session state, response sequencing, tools, guardrails, history, handoffs, listeners, cleanup |
| `realtime-transport-audio-and-events.md` | WebRTC, WebSocket, SIP, Twilio, Cloudflare, connection state, audio formats, transcripts, event payloads |
| `sandbox-runtime-and-provider-boundaries.md` | Sandbox preparation, sessions, manifests, mounts, path grants, snapshots, credentials, timeout, resume, cleanup |
| `extension-adapter-boundaries.md` | AI SDK model/UI adapters, provider metadata, usage, reasoning, tool-call translation, aborts, stream completion |

## Agent, runner, and items
> `.agents/references/agent-definition-and-run-context.md`, `runner-lifecycle.md`, `run-item-and-stream-lifecycle.md`

- Agent: resolve dynamic `instructions`, callable tool/handoff enablement per turn with current `RunContext`; do not cache one run's resolved set on a reusable `Agent` (`.agents/references/agent-definition-and-run-context.md:7-9`).
- `Agent.clone()` is a shallow configuration copy, not deep isolation of tools/hooks/handoffs/models (`.agents/references/agent-definition-and-run-context.md:9`).
- Context: `RunContext.context` is application-local, not model input; `RunContext.usage` is the run-wide accumulator merged exactly once per attempt; forks share app object/usage/approvals with scoped `toolInput` via `withToolInput()` / `withoutToolInput()` (`.agents/references/agent-definition-and-run-context.md:15-18`).
- Runner: count a turn when a model call starts; resuming an approval does not consume another turn; input guardrails run only for starting agent + initial input; output guardrails run only on selected final output (`.agents/references/runner-lifecycle.md:5-9`).
- Streaming parity: streaming must not change eventual state transition; streamed result owns a background loop that cancellation must abort cleanly; delay end-of-run/trace completion until tools, guardrails, persistence, and stream loop settle (`.agents/references/runner-lifecycle.md:12-17`).
- Items: keep `rawItem` (replay/persistence) distinct from `RunItem` wrapper identity/attribution; separate call from output items; match tool-search updates by provider call ID, then item ID (`.agents/references/run-item-and-stream-lifecycle.md:5-11`).
- Replay: drop pending hosted calls lacking outputs; never leak SDK-only `customData` into provider input (`.agents/references/run-item-and-stream-lifecycle.md:13-17`).

## Conversation, session, and RunState
> `.agents/references/conversation-state-ownership.md`, `session-persistence.md`, `runstate-schema-and-resume.md`

State-owner table (verbatim):

| Strategy | Owner | Next model input |
| --- | --- | --- |
| Explicit `result.history` replay | Application | Full replay-ready history plus new input |
| SDK `Session` | Application storage plus runner | Stored history combined with new input |
| `conversationId` | OpenAI Conversations/Responses | Conversation ID plus new delta |
| `previousResponseId` | OpenAI Responses | Previous response ID plus new delta |
| `RunState` resume | Serialized SDK run | Continue the same interrupted run |

Source: `.agents/references/conversation-state-ownership.md:7-18`.

- `ServerConversationTracker` owns sent/acknowledged bookkeeping; capture latest response that has an ID; reconcile streaming aborts differently before first event vs after partial tool-call events (`.agents/references/conversation-state-ownership.md:20-25`).
- `callModelInputFilter` receives a deep-cloned payload by default; with `preserveInputIdentity` it receives a shallow-copied array that must be treated as immutable (`.agents/references/conversation-state-ownership.md:27`).
- Session contract: `getItems(limit)` returns latest window chronologically; `addItems()` appends; `popItem()` removes newest; `clearSession()` clears (`.agents/references/session-persistence.md:6-8`).
- Per-turn writes use one-shot helper plus persisted-item count; `_currentTurnPersistedItemCount` counts post-conversion written items and survives resume (`.agents/references/session-persistence.md:18-21`).
- `RunState.serialize()` emits `CURRENT_SCHEMA_VERSION`; deserialization accepts every version in `SUPPORTED_SCHEMA_VERSIONS`; bump on released-meaning change; unreleased `main` versions may fold (`.agents/references/runstate-schema-and-resume.md:6-9`).
- Rehydrate agents from graph reachable from starting agent; same-name distinct agents are ambiguous without serialized identity (`.agents/references/runstate-schema-and-resume.md:13-15`).

## Tools, MCP, schema, and Zod
> `.agents/references/tool-identity-and-routing.md`, `tool-execution-and-approval-lifecycle.md`, `mcp-transport-cache-and-shims.md`, `schema-and-zod-boundaries.md`

- Identity layers kept distinct: declared name, namespace, qualified lookup name, model-visible name, display name, provider call ID, item ID; use `toolQualifiedName()` and `toolIdentity.ts` / `tooling.ts` helpers (`.agents/references/tool-identity-and-routing.md:5-7`).
- MCP prefixing changes only the model-visible wrapper name; `callTool` keeps the original MCP name; hosted MCP approval identity is server label + tool name (`.agents/references/tool-identity-and-routing.md:16-18`).
- Execution: normalize model output into a plan before side effects; parse/validate args before approval; default to starting all function calls or honoring the concurrency cap while preserving output order (`.agents/references/tool-execution-and-approval-lifecycle.md:6-9`).
- Approval scope is tool identity + call ID; undecided becomes public interruption; `preApprovalInputGuardrails` may run early but successful guardrails re-run after approval (`.agents/references/tool-execution-and-approval-lifecycle.md:11-13`).
- Tool choice: with `resetToolChoice`, clear forced/named choice after that agent uses a tool; preserve explicit `none`; do not mutate reusable agent settings (`.agents/references/tool-execution-and-approval-lifecycle.md:23`).
- MCP: each server owns its client session + transport; strict connect failure cleans up connected and failing servers; timeout/abort does not prove remote cleanup (`.agents/references/mcp-transport-cache-and-shims.md:6-9`).
- Cache assumes stable schemas until `invalidateToolsCache()` / `invalidateServerToolsCache()`; rebind wrappers to current server after reconnect (`.agents/references/mcp-transport-cache-and-shims.md:11-13`).
- Schema: keep runtime validator, model-visible JSON Schema, strictness flag, and invocation args aligned; `tool()` accepts Zod or plain JSON Schema (`.agents/references/schema-and-zod-boundaries.md:5-7`).
- Zod compat via `zodCompat.ts` / `zodJsonSchemaCompat.ts`; strict schemas close objects and align required fields; copy caller-owned plain schemas before normalization (`.agents/references/schema-and-zod-boundaries.md:11-19`).

## Models, tracing, sandbox, realtime, extensions, public API
> `.agents/references/model-provider-and-conversion-boundaries.md`, `tracing-and-runtime-context.md`, `sandbox-runtime-and-provider-boundaries.md`, `realtime-session-lifecycle.md`, `realtime-transport-audio-and-events.md`, `extension-adapter-boundaries.md`, `public-api-package-and-runtime-boundaries.md`

- Model: `Model` normalizes to `getResponse()` / `getStreamedResponse()`; `ModelProvider` resolves names and owns caches/transports; explicit agent model wins over runner/default placeholder (`.agents/references/model-provider-and-conversion-boundaries.md:5-7`).
- No duplicated provider validation: add SDK-side validation only for SDK-owned invariants (ambiguous routing, collisions, invalid persisted state, unsafe side effects), not to fail earlier than an actionable provider error (`.agents/references/model-provider-and-conversion-boundaries.md:17-21`).
- `providerData` is namespaced extension data; strip SDK-reserved keys before forwarding (`.agents/references/model-provider-and-conversion-boundaries.md:25`).
- Model retries are opt-in with abort/replay-safety vetoes first; WebSocket Responses mode serializes per-session access and closes only session-owned sockets (`.agents/references/model-provider-and-conversion-boundaries.md:31-33`).
- Tracing: trace owns spans, active context sets parentage; Node uses `AsyncLocalStorage`, browser/workerd use compatible shims; `traceIncludeSensitiveData` gates model/tool I/O plus exception/rejection text (`.agents/references/tracing-and-runtime-context.md:5-21`).
- Sandbox: serialized session state/manifests/mounts/provider values are untrusted; never serialize live clients, secrets, API keys, or host capabilities; default remote mounts to create-time declare → unmount-on-close, with dynamic/snapshot/resumable mounts opt-in (`.agents/references/sandbox-runtime-and-provider-boundaries.md:5-7,27-31`).
- Realtime session owns active agent, history, MCP tools, sequencing, executions, guardrails, one transport subscription; `ResponseCreateSequencer` serializes create/cancel; audio storage is opt-in (`.agents/references/realtime-session-lifecycle.md:5-15`).
- Transport contract is `RealtimeTransportLayer` (WebRTC/WebSocket/SIP/Twilio/Cloudflare); keep state machines explicit (connecting/connected/transient/terminal/closing/closed); preserve negotiated audio formats across updates/handoffs (`.agents/references/realtime-transport-audio-and-events.md:5-13`).
- Adapters translate protocols without redefining runner contracts; keep optional deps behind `@openai/agents-extensions` subpaths; preserve per-call provider metadata (e.g. reasoning signatures) on the matching call (`.agents/references/extension-adapter-boundaries.md:5-15`).
- Packages: `@openai/agents-core` (provider-neutral), `-openai` (OpenAI models/sessions/tools/tracing export), `-realtime` (sessions/transports), `-extensions` (optional integrations), `agents` (convenience bundle) (`.agents/references/public-api-package-and-runtime-boundaries.md:6-8`).
- Importing `@openai/agents` installs default OpenAI provider + tracing exporter; provider-neutral consumers import `@openai/agents-core` (`.agents/references/public-api-package-and-runtime-boundaries.md:13`).

## Changeset and release skills
> `.agents/skills/changeset-validation/`, `.agents/skills/final-release-review/`, `.agents/skills/pnpm-upgrade/`

- Quick start local: `pnpm changeset:validate-prompt`, then judge with `references/validation-prompt.md` and respond `{ok, errors, warnings, required_bump}` (`.agents/skills/changeset-validation/SKILL.md:8-15`).
- Branch rule: if any `.changeset/*.md` already in branch diff, update it (one-line summary of primary change vs `main`); do not add a new file (`.agents/skills/changeset-validation/SKILL.md:28-30`).
- Verdict JSON shape and bump policy (verbatim excerpt):

```json
{ "ok": true, "errors": [], "warnings": [], "required_bump": "patch" }
```

`required_bump` is `patch` by default, `minor` only for breaking/dropped-support/significant workflow change, `major` only after first major release, `none` when no package changes; experimental/preview-labeled additive features may stay `patch` (`.agents/skills/changeset-validation/references/validation-prompt.md:8,12`).
- Allowed packages table:

| Allowed value |
| --- |
| `@openai/agents` |
| `@openai/agents-core` |
| `@openai/agents-extensions` |
| `@openai/agents-openai` |
| `@openai/agents-realtime` |

Source: `.agents/skills/changeset-validation/scripts/changeset-prompt.mjs:10-16`.
- `changeset-assign-milestone.mjs` maps release bump to `X.Y.x` milestones (`patch` → lowest, `minor` → next, `major` → next major) and PATCHes the PR milestone via GitHub API (`.agents/skills/changeset-validation/scripts/changeset-assign-milestone.mjs:117-145`).
- `final-release-review` audits `BASE_TAG...TARGET` in pre-release-planning vs final-candidate mode, treats Changesets as bump truth, defaults to GREEN unless a proven blocker (regression, invalid Changesets state, unmigrated break, data-loss/security, broken packaging) (`.agents/skills/final-release-review/SKILL.md:5-30`).
- `pnpm-upgrade` resolves `PNPM_VERSION` + `PNPM_INTEGRITY` from npm registry, `ACTION_TAG` → `ACTION_SHA` via GitHub API + `git ls-remote`, preflights both `pnpm-lock.json`/`exe-lock.json` bootstraps with `scripts/preflight.mjs`, then `pnpm self-update`, `packageManager` alignment, and hand-edited workflow pins (`.agents/skills/pnpm-upgrade/SKILL.md:11-41`).

## Review, kickoff, strategy, and PR skills
> `.agents/skills/implementation-final-review/`, `implementation-kickoff/`, `implementation-strategy/`, `pr-draft-summary/`

- Tier table (verbatim boundary column condensed): Lightweight = spelling/comments/formatting only → self-check; Ordinary = local behavior within contract → one independent reviewer; High risk = security/credentials/persistence/concurrency/compat/exports/protocol/cross-provider or validated P0/P1 → two reviewers + `high-risk-review.md` protocol (`.agents/skills/implementation-final-review/SKILL.md:15-27`).
- Ordinary review: finish tests/formatting first, hand reviewer request + scope contract + target/base/head + task paths + full diff + refs + focused-check results, freeze content during review, fix as one batch, re-review changed content (`.agents/skills/implementation-final-review/SKILL.md:31-47`).
- Kickoff sections 2–8: detached worktree at `origin/main` → implement without task commits → replay onto latest main via stash → `$implementation-final-review` + `$changeset-validation`/`$code-change-verification` → `$pr-draft-summary` handoff → recheck main, create exact suggested branch, stage only shipped manifest, one commit → `validate_handoff.py` check; never push/PR, never delete others' worktrees/branches (`.agents/skills/implementation-kickoff/SKILL.md:28-57`).
- Handoff validator enforces: worktree root, clean status, no hidden `assume-unchanged`/`skip-worktree` flags, exact branch, single parent equal to base, exactly one commit ahead, committed paths equal shipped manifest, non-empty subject, required `Co-authored-by` trailers (`.agents/skills/implementation-kickoff/scripts/validate_handoff.py:174-197`).
- Strategy scope contract records: (1) required behavior, (2) compatibility requirements, (3) intentionally unsupported cases, (4) supported alternative or `none` (`.agents/skills/implementation-strategy/SKILL.md:22-29`).
- Complexity reset triggers on repeated same-dimension findings, reflection/module-interop inference, recursive/new-state demands, or mechanics-enumerating tests; freeze spec, map diff to retain/replace/delete, rebuild tests around required/supported/representative-unsupported (`.agents/skills/implementation-strategy/SKILL.md:37-55`).
- `pr-draft-summary` close-out gate: inspect real diff; run for runtime/test/example/build-config/behavioral-doc changes; collect branch, status, untracked, `BASE_REF=origin/main`, `BASE_COMMIT=$(git merge-base ...)`, name-only/stat, commits ahead; output Branch suggestion + Title + Description block with `#123` / `owner/repo#123` reference normalization (`.agents/skills/pr-draft-summary/SKILL.md:6-27,48-59`).

## Docs, maintainer, probe, logging, coverage skills
> `docs-sync/`, `maintainer-review/`, `examples-run-analysis/`, `runtime-behavior-probe/`, `sensitive-logging-audit/`, `test-coverage-improver/`, `openai-knowledge/`

- `docs-sync`: confirm scope/base branch → feature inventory from topic/diff → doc-first pass under `docs/src/content/docs` (excluding `openai/`) → code-first mapping → gap/inaccuracy classification → tier via `AGENTS.md` → report or authorized English-only edits with compilable `examples/docs/<area>/` snippets imported via `?raw` (`.agents/skills/docs-sync/SKILL.md:10-55`).
- `maintainer-review`: desk review only, read-only GitHub, no `gh` writes; need statuses `Demonstrated` / `Plausible but unproven` / `Already covered` / `Unsupported`; only `Demonstrated` may be merge-worthy; synthetic edge values (`NaN`, impossible enums, corrupted typed objects) default to Close (`.agents/skills/maintainer-review/SKILL.md:42-62,88-94`).
- `examples-run-analysis`: read-only analysis of completed `pnpm examples:workflow:start` evidence (newest `.tmp/examples-start-logs/main_*.log` with `Done.` footer + per-example logs + `scripts/run-examples-workflow.sh`); never execute/control processes (`.agents/skills/examples-run-analysis/SKILL.md:5-17`).
- `runtime-behavior-probe`: invocation authorizes planning only; each probe needs explicit approval disclosing source, command, material, capabilities, side effects; disposable probes in temp dir (`probe.ts` + temp `tsconfig.json`, `pnpm exec tsc --noEmit`, `pnpm exec tsx`), never under `examples/`/`packages/` unless asked; modes `single-shot` / `repeat-N` / `warm-up + repeat-N` (`.agents/skills/runtime-behavior-probe/SKILL.md:8-29,44-56`).
- `sensitive-logging-audit`: flags are narrow — `dontLogModelData` (LLM I/O) and `dontLogToolData` (tool I/O); names/IDs/counts/timings are operational unless traced to payload; disposition every dynamic sink as `model` / `tool` / `model+tool` / `operational` / `uncertain`; fix only sentinel-reproduced leaks via `logModelActionError` / `logToolActionError` (`.agents/skills/sensitive-logging-audit/SKILL.md:27-32,57-80,90-101`).
- `test-coverage-improver`: reuse `coverage/coverage-summary.json` / `coverage-final.json` / `lcov.info` when fresh, else run `pnpm test:coverage`; place tests under `packages/<pkg>/test/`; finish with `$implementation-final-review`, final `pnpm test:coverage`, and `$code-change-verification` (`.agents/skills/test-coverage-improver/SKILL.md:15-22`).
- `openai-knowledge`: use `mcp__openaiDeveloperDocs__search_openai_docs` then `fetch_openai_doc` (plus `get_openapi_spec` / `list_api_endpoints` for schemas); base answers on fetched text; setup via `codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp` (`.agents/skills/openai-knowledge/SKILL.md:11-26`).
- Truncated in chunk, not fully grounded here: `changeset-prompt.mjs` tail, `final-release-review/SKILL.md` tail, `implementation-final-review/references/high-risk-review.md`, `references/reviewer-brief.md`, `scripts/prepare_review_round.py` tail, `scripts/review_protocol.py`, `scripts/review_state.py`, `scripts/test_review_protocol.py`, `scripts/test_review_state.py`, `skills/implementation-strategy/SKILL.md` tail, `skills/maintainer-review/SKILL.md` tail, `references/evaluation-framework.md` tail, `skills/runtime-behavior-probe/SKILL.md` tail, `skills/sensitive-logging-audit/scripts/inventory-logging.mjs` tail, `scripts/inventory-logging.test.mjs` tail, `skills/runtime-behavior-probe/templates/typescript_probe.ts` tail, `skills/pr-draft-summary/SKILL.md` tail.

**Covers:** `.agents/references/` (README + 17 boundary documents) and `.agents/skills/` (changeset-validation, code-change-verification, docs-sync, examples-run-analysis, final-release-review, implementation-final-review, implementation-kickoff, implementation-strategy, maintainer-review, openai-knowledge, pnpm-upgrade, pr-draft-summary, runtime-behavior-probe, sensitive-logging-audit, test-coverage-improver)
