> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: trpc-group/trpc-agent-go

## Claims vs. evidence
- Claim: "production agent systems" in one Go-native stack (README.md:34-37). Evidence supports the breadth: LLM/graph/remote-service agents, streaming runner with cancellation, session/memory/artifact stores, RAG, eval, and OTel telemetry are all present as real packages, not stubs.
- Claim: GraphAgent is "functionally equivalent to LangGraph for Go" (README.md:46-47). Partially evidenced: `graph/` has Pregel-style channels, conditional routing, checkpoints (inmemory/redis/sqlite), interrupts with resume, retries, and per-node cache — but the digest cites no conformance tests or parity matrix against LangGraph, so equivalence is asserted, not demonstrated.
- Claim: automatic prompt caching with "90% savings on cached content" (README.md:55). No supporting measurement appears anywhere in the digest or wiki pages; savings of that size are provider- and workload-dependent, so treat it as a best-case provider figure, not a framework result.
- Claim: Hermes-style self-evolution that reviews sessions and publishes reusable skills (README.md:53-54). Strongly evidenced: `evolution/` has async review workers, a revision lifecycle (pending → shadow → pending_approval → active), Spec/Safety/Effectiveness/Human gates, an approval service with rollback, and a GEPA-style optimizer with holdout-gated promotion.
- Claim: "enterprise-grade, secure, and controllable" OpenClaw runtime (blog/openclaw.md). Weakly evidenced: the sandbox backend does have `PermissionProfile`s and path/network policies, and guardrails cover approval, prompt-injection, and unsafe intent — but there is no cited security audit, red-team result, or isolation benchmark.
- Claim: quality measured "over time" via eval sets plus metrics (README.md:56). Evidenced structurally (`evaluation/` with inference/evaluate phases, deterministic and LLM-judge metrics, persisted results) but the only end-to-end example cited is a toy city-lookup demo, not a published quality trend.
- Claim: "concurrent, observable, easy to deploy" services (README.md:39-40). Credible on concurrency and observability (streaming runners, `errgroup`-parallel best-of-N, four OTel meters, trace/metric/semconv packages); "easy to deploy" is less evidenced given the multi-module layout, per-backend registries, and extensive `Option` surface a newcomer must wire.
- Claim: rich tool ecosystem with safe execution (README.md:49-52). Evidenced: function/agent/capability-search tools, deferred tool search behind one `tool_search` function, permission allow/deny/ask, retry policies, and sandboxed code executors with artifact bridging.
- Overall: the framework's existence claims check out; its magnitude claims (equivalence, savings, enterprise-grade) outrun the evidence provided.

## Genuinely new vs. repackaged
- Genuinely distinctive: the Go-native combination of Pregel graph execution, a streaming turn-based runner, and five serving frontends (A2A v0/v1, AG-UI, OpenAI-compatible, tRPC-Agent, evaluation/promptiter) in one module — no Python agent framework offers this deployment shape.
- Genuinely distinctive: the self-evolution pipeline design — immutable skill revisions with an active pointer, stale-parent rejection, rollback-before-write ordering, opt-in auto-expire sweeper, and GEPA optimization feeding update revisions — goes beyond the usual "write what you learned to memory" loop.
- Unusual and real: CI-level agent-loop benchmark budgets (`budgets.json` with hard `B/op` and `allocs/op` caps enforced by `benchguard`) — performance-as-policy is rare in agent frameworks.
- Repackaged table stakes: chain/parallel/cycle orchestration, the RAG pipeline (chunk → embed → vector store → retrieve → rerank), LLM-judge evals, failover/hedge model wrappers, function/MCP tools, and OTel tracing all follow established patterns.
- Ported, not invented: the OpenClaw-shaped gateway, the Anthropic SKILL.md spec implementation, and A2A/AG-UI/MCP protocol support are interoperability work — valuable, but adoption of others' standards.
- Borrowed with credit: the GEPA-style skill optimizer, Pregel channel semantics, JSON-repair and tool-schema helpers, and the OTel-to-Langfuse span transformer are acknowledged adaptations of known techniques, competently integrated rather than novel.
- Net: the novelty is architectural (Go service shape + learning loop + serving surface), not algorithmic; nearly every individual primitive has a Python precedent.

## Weaknesses and blind spots
- Breadth risk: ~16 subsystems plus a large `internal/` machinery surface suggest a big maintenance footprint; adopting one piece (say, the runner) drags in framework-wide conventions.
- Stringly-typed core: despite "type-safe graph" marketing, shared state is `type State map[string]any` with string-key conventions (`configurable`, `__resume_map__`, channel prefixes) — a known source of silent key-mismatch bugs at scale.
- Gates are optional and nil-safe: with no gates configured the worker "publishes reviewer output directly," so the safety story depends entirely on operator configuration, and misconfiguration fails open toward auto-published skills.
- Auto-expire auto-promotes stale `pending_approval` revisions by age (FIFO), which can promote a merely unreviewed skill rather than a good one when human review lags.
- LLM-provider coverage is narrow (openai/anthropic/gemini/ollama/hunyuan per the digest) with no cited story for self-hosted or regional providers an enterprise platform may require.
- No performance or cost numbers anywhere in the digest: no latency/throughput figures, no eval-judge cost analysis, no memory-store scaling data (Chroma/redis/mongo backends are listed, not benchmarked).
- Docs risk: bilingual MkDocs plus per-capability examples is good, but several wiki pages note truncated source chunks, hinting docs may lag the fast-moving codebase.
- Team/swarm surface adds coordination hazards: swarm handoffs need explicit loop guards (`MaxHandoffs`, repetitive-handoff windows) and coordinator mode funnels members through tool calls — both are misconfiguration-sensitive distributed patterns.
- Storage seam repetition is a smell: every backend repeats the same builder/registry boilerplate (chroma, elasticsearch, clickhouse, qdrant, s3, redis…), which widens the API without deepening it and raises the cost of keeping backends consistent.
- Blind spot: multi-tenancy, PII redaction scope, and skill-poisoning threat models for the self-evolution loop are not addressed in the material reviewed.

## Applicability
- Good fit when the agent must live inside a Go service mesh: single binary, context cancellation, streaming events, and OTel-first observability match platform engineering constraints better than a Python sidecar.
- Good fit for protocol-facing agents: A2A agent cards with event tunneling, AG-UI SSE routes, and an OpenAI-compatible `/chat/completions` shim cover frontend, agent-to-agent, and drop-in-replacement serving without extra glue.
- Good fit for workflows needing durability and humans-in-the-loop: checkpointed graphs with time travel, interrupt/resume, and subgraph-agent tools map directly onto approval-gated business processes.
- Poor fit for rapid prompt-and-tool experimentation, where Python's ecosystem (evaluators, notebook iteration, provider breadth) still iterates faster.
- Poor fit as a first agent framework for a team with no Go depth: the `Option`-heavy wiring, multi-backend registries, and graph checkpoint concepts assume comfort with Go service engineering.
- **Relevance to my work**
  - AI/ML engineering: reuse the eval harness shape (eval sets → inference → judge metrics → persisted results), the promptiter server, and best-of-N candidate selection with `WithRequirePassingCandidate` as a pattern for our own model-quality loops.
  - Agentic systems: the runner plugin chain, Ralph-loop verifiers, guardrail ordering (unsafe-intent → prompt-injection → approval), and skill repositories with scoped visibility are directly portable control-plane ideas.
  - Elisity data platform: session/memory backends (redis/mongodb), the knowledge RAG pipeline over product docs, artifact stores (s3/cos), and A2A/MCP interop match a Go-based data-plane agent for support, DevOps, and data-assistant use cases.

## What this changes
- It weakens the default assumption that production agents must be Python: the full loop (serve → execute → remember → evaluate → self-improve → observe) is shown implementable as deployable Go.
- It makes skill self-evolution a concrete engineering pattern rather than a demo trick: revisions, gates, human approval, rollback, and optimizer evidence give a template worth copying even outside this framework.
- It raises the bar for agent CI: benchmark budgets on the agent loop and E2E server/session harnesses (including mock-model matrices) are practices worth adopting regardless of language.
- It does not change the fundamentals: RAG, orchestration, and eval-judge limitations remain; the digest gives no reason to believe Go agents reason better, only that they deploy and integrate better.
- It reframes build-vs-buy for platform teams: instead of a Python sidecar plus glue, a team already running Go can own the agent runtime, session stores, and protocol servers as ordinary services with familiar CI, lint, and release workflows.
- It suggests eval-first agent development as the default: with eval sets, best-of-N selection, and prompt iteration all built in, shipping an unevaluated agent looks increasingly negligent rather than merely hasty.

## Verdict
- Adopt the ideas (evolution revision lifecycle, runner plugin/global-hook shape, protocol-first serving, loop benchmark budgets) into our own agent work now; they are the highest-value, lowest-risk takeaways.
- Trial the framework itself with a bounded pilot — e.g., one Go service agent using runner + function/MCP tools + session/memory + the evaluation harness — and require measured latency, cost, and quality data before wider use.
- Define pilot exit criteria up front: p95 turn latency, cost per resolved task, eval pass rate trend over at least three runs, and an incident-free human-approval cycle for one evolved skill.
- Watch the self-evolution loop and provider coverage mature: demand published benchmarks, multi-tenancy guidance, and skill-poisoning mitigations before trusting auto-published skills in production.
- Skip full-platform commitment for now: breadth plus unproven magnitude claims (LangGraph equivalence, 90% caching, enterprise-grade security) do not yet justify migration. Overall call: **trial**.
