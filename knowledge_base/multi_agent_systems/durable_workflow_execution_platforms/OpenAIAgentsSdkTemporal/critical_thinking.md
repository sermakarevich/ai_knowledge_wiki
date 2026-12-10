> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Production-ready agents with the OpenAI Agents SDK + Temporal | Temporal

## Claims vs. evidence
- Claim: prototypes become "crash-proof" production apps "without adding any extra complexity."
- Evidence offered: haiku hello-world and deep-research demo, Temporal GUI screenshots showing implicit Activities, OpenAI tracing carryover. No failure-injection numbers, recovery-time benchmarks, or overhead measurements in the digested material.
- Claim: survives rate-limited LLMs, spotty networks, and mid-run crashes while saving compute and tokens.
- Evidence offered: mechanism explanation (Workflow tracks invocations, Activities hold LLM/API calls, resume from stored progress). Plausible given Temporal semantics, but no quantified retry/wait behavior, token savings, or long-run chaos test.
- Claim: "fix the bug and continue execution of running apps."
- Evidence offered: asserted as Durable Execution property, not demonstrated with a versioned-workflow example in the digest/wiki excerpts.
- Claim: horizontal per-micro-agent scale falls out automatically via event-driven dispatch.
- Evidence offered: architectural argument plus deep-research trace with parallel search agents. No throughput, latency, or capacity-planning data.
- Claim: migration is non-breaking; prototype on local dev with "zero friction."
- Evidence offered: three-step model (define agents unchanged, orchestrate in Workflow, call Runner).
- Open-source Preview repo and README support the claim for Python, especially after the noted March 2026 GA, but friction claims are unmeasured.
- Claim: OpenAI tracing and Temporal visibility compose cleanly.
- Evidence offered: integration emits data into OpenAI tracing plus Temporal GUI Activity views in demos, but no trace-sampling, retention, or multi-agent correlation detail.

## Genuinely new vs. repackaged
- Genuinely new: exploiting the Runner abstract base class to ship a Temporal Runner subclass that turns each `Runner.run` into an implicit Temporal Activity with OpenAI tracing emission. That seam is the integration's clever, minimal contribution.
- Genuinely new for SDK users: handoffs and sequential `Runner.run` orchestration preserved verbatim inside a Workflow.
- Existing agent graphs therefore gain retries and checkpointing without rewriting orchestration call sites.
- Repackaged: Durable Execution itself — Workflows for orchestration, Activities for fallible calls, tracked arguments/results, compensation, resume-after-crash.
- Long-standing Temporal value applied to a new workload, not a new execution model.
- Repackaged: "agents are distributed systems" framing and microservice-like per-agent scaling argument. True, but it restates event-driven scale rather than proving agent-specific scheduling gains.
- Repackaged: developer-productivity slogans ("code the happy path", "simple but out of the way"). Shared tenets, not technical mechanisms.

## Weaknesses and blind spots
- Ops cost ignored: Temporal cluster, task queues, workers, and versioning burden are absent from the "no extra complexity" story.
- App code is simpler, the deployed system is not, and that tradeoff is never priced.
- Determinism constraints unaddressed: Workflow code must be deterministic, yet agent orchestration invites randomness, clocks, and direct LLM calls.
- The digest never states what is forbidden inside the Workflow vs. Activities.
- Granularity questions: durability is per-agent-invocation, while the low-level loop shows `invoke_model` / `invoke_tool` Activities.
- A 10-second `schedule_to_close_timeout` looks far too tight for real LLM calls; retry/timeout tuning guidance is missing.
- Exactly-once illusions: retries of tool-calling agents demand idempotency, side-effect isolation, and human-in-the-loop Updates/Queries.
- None of those are worked through beyond naming the primitives.
- Silent primitives: Guardrails and Sessions get no durability story — where memory lives, how it replays, and what happens to long transcripts under replay bloat is unstated.
- Production gaps: no latency/cost overhead of history-backed execution, no long-horizon state growth, no evals, no security/tenancy/PII story for persisted histories and traces.
- No failure-mode taxonomy: poisoned inputs, looping handoffs, runaway parallel fan-out, and non-retryable tool errors receive no budget, guard, or kill-switch discussion.
- Maturity skew: GA noted only for Python SDK; TypeScript/Java/Go/.NET/Ruby/PHP Temporal support does not imply agent-integration parity, and post-time status was Public Preview with no production adopter cited.

## Applicability
- Fits: multi-step, long-running, tool-using agent pipelines where a crash near the end is expensive.
- Parallel fan-out research/search swarms with uneven per-agent load, and teams already comfortable operating Temporal, benefit most.
- Does not fit: single-shot chat wrappers, latency-sensitive interactive loops where Workflow replay adds risk, or teams unwilling to run Temporal infrastructure for modest reliability gains.
- **Relevance to my work**
  - AI/ML engineering: useful template for making LLM retry, backoff-on-rate-limit, and crash-resume declarative instead of hand-rolled; adopt timeout/retry/idempotency review before copying the 10-second example.
  - Agentic systems: handoff-preserving durability and parallel Workflow fan-out map directly to triage → plan → search → write topologies; requires explicit rules for what lives in Workflows vs. Activities.
  - Elisity data platform: relevant where agent-assisted data workflows (ingest triage, enrichment, report synthesis) must survive flaky connectors and long runs; persist histories with redaction and per-tenant isolation before treating it as production-ready.

## What this changes
- Lowers the prototype-to-production rewrite risk for OpenAI SDK users willing to standardize orchestration on Temporal Workflows from day one.
- Shifts reliability work from bespoke try/except and checkpoint code to infrastructure: task queues, workers, history, and GUI observability plus OpenAI tracing.
- Makes per-agent capacity scaling an operations decision (add Workflow/Activity workers) rather than an application refactor.
- That gain comes at the price of adopting Temporal's programming constraints and operating its control plane.
- Does not change the need for evals, guardrail design, memory governance, and cost control; it only makes the execution substrate survivable.
- Does not change the need for evals, guardrail design, memory governance, and cost control; it only makes the execution substrate survivable.

## Verdict
- Strongest reason to care: a genuinely minimal seam — subclassed Runner plus implicit Activities — that buys retries, resume, observability, and scale without rewriting agent logic.
- Strongest reason to hesitate: "no complexity" counts only app lines, not the distributed system you must now version, operate, and keep deterministic.
- Practical path: prototype the hello-world and one fan-out pipeline locally, load-test rate-limit waits and crash-resume.
- Audit Workflow determinism, idempotency, timeouts, and history growth before committing.
- Overall: a sound durability layer for serious agent pipelines, oversold as free; worth hands-on validation now that Python is GA. **trial**
