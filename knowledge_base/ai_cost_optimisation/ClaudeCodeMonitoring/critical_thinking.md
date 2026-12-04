> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: Monitoring - Claude Code Docs

This is vendor reference documentation, not a research paper. It makes few "claims" in the argumentative sense. It states what the product emits. So the useful question is: what can you trust, what is missing, and what is it worth to us.

## Claims vs. evidence

- **"You can track usage, cost and tool activity across an organization."** Supported by the schema itself: eight metrics, many events, optional traces. But the page offers no worked example, no sample dashboard and no measured overhead. The claim is "possible", not "shown".
- **Cost metrics.** The docs admit they are approximations and that official billing comes from the API provider. They also admit an earlier bug: before v2.1.214, streams reporting usage over several frames inflated cost and tokens by roughly one extra request. So historic data may be wrong.
- **Privacy: "data goes only to the endpoint you configure."** Plausible and consistent with the opt-in flags. Yet the docs also mention Anthropic's separate telemetry (`[Anthropic telemetry]` debug lines) and say Anthropic drops `vcs.*` keys. That means two telemetry streams exist, and the page does not fully describe what the second one contains.
- **Redaction by default.** Well specified (prompts, responses, tool details, raw bodies each have a flag). But redaction of names is partial: "third-party", "custom", "custom_skill" labels hide exactly what an auditor often wants, until you turn on `OTEL_LOG_TOOL_DETAILS`.
- **Correlation across events.** `prompt.id`, `request_id`, `tool_use_id` joins are documented. The docs themselves warn that transcript joins are internal and "can break on any release". That is an honest caveat, and it weakens the claim of reliable correlation.
- **Version-gated features.** Many fields need v2.1.202 to v2.1.283. The claim "works across the fleet" only holds if the fleet is on recent versions.

## Genuinely new vs. repackaged

- **Repackaged:** OTLP, gRPC/HTTP, mTLS, Prometheus, console exporters, SIEM export, `OTEL_RESOURCE_ATTRIBUTES` for team labels, the cardinality-versus-storage tradeoff. All standard OpenTelemetry practice.
- **Genuinely specific to coding agents:**
  - Cost and tokens split by `query_source` (main, subagent, auxiliary), `speed`, `effort`, and cache read/creation tokens. This is what makes cost-lever analysis possible.
  - Events for compaction (`pre_tokens`, `post_tokens`, `precompute_reuse`), subagent completion, skill activation, plugin load, hook execution.
  - `api_refusal` as a separate event because refusals arrive on a successful stream.
  - Managed-settings telemetry: hash of the resolved policy, helper state, retention sweep. This gives compliance drift detection, not just usage.
  - Tracing that ties one prompt to its LLM calls, hooks and tools (beta).
- **Net:** the plumbing is standard; the schema of agent-specific events is the real contribution.

## Weaknesses and blind spots

- **No outcome metrics.** Lines of code, commits and PRs count activity, not quality or value. Nothing measures accepted-and-kept code, rework, or task success. ROI claims would need other data.
- **Cost is approximate and API-priced.** For subscription users it is a proxy, not a bill. Nothing here reconciles with invoices.
- **Fragile identity.** With API key, Bedrock, Google Cloud or Foundry auth, only `user.id` and `session.id` are filled. Per-person attribution then depends on you adding labels by hand.
- **Silent failure modes.** If the headers helper fails, nothing is exported until it recovers. Missed `retention_sweep` events are normal (sweeps get delayed, `-p --bare` emits none), so "no event" is ambiguous. The 411 chunked-encoding bug (v2.1.191 to before v2.1.212) shows exporters can break on upgrade.
- **Env-var configuration sprawl.** Dozens of `OTEL_*` and `CLAUDE_CODE_*` variables, with subtle rules: no default protocol, per-signal overrides, managed settings silently stripping developer variables, subprocesses not inheriting `OTEL_*`. Easy to misconfigure.
- **Cardinality traps.** Session ID and account UUID default to on for metrics; custom team labels multiply series. Cost of the monitoring itself is not estimated.
- **Beta surface.** Tracing and detailed beta tracing are not stable schema.
- **Sensitive data risk.** `OTEL_LOG_RAW_API_BODIES` exports whole conversations. The docs warn about it, but give no guidance on retention, access control or legal review of the collector.
- **Single-vendor view.** Only Claude Code is covered. Mixed fleets (other agents, direct API calls) need other instrumentation.
- **Reading note:** this analysis rests on the digest and wiki, not on running the exporter.

## Applicability

The most useful part is cost attribution plus the lever data: it lets us measure the cost drivers (context size, turns, output, price per token) on real sessions, not on a model.

**Relevance to my work**

- **AI/ML engineering**
  - `cost.usage` and `token.usage` by `model`, `effort`, `speed`, `query_source` and token type give real data for cost-lever experiments (cache hit share, effort level, subagent share).
  - `compaction` events show how often and how much context is trimmed; `api_request` per `prompt.id` gives per-prompt cost distributions.
  - `api_refusal`, `api_error` and `api_retries_exhausted` give reliability numbers.
- **Agentic systems**
  - Subagent, skill, hook and plugin events give a trace of what an agent run actually did. The `claude_code.interaction` root span with child spans matches how we would debug our own agent runs.
  - The design pattern (prompt ID as join key, redaction-by-default, opt-in content flags) is worth copying in our own agent harnesses (e.g. the agentic_factory workflows).
  - Caution: `subagent_completed.total_tokens` covers only the final request. Use the cost counters for rollups.
- **Elisity data platform**
  - Team, department and cost-center labels can flow into the existing AWS data lake (via an OTel collector) and be queried with Athena next to other engineering data.
  - Managed-settings events (`managed_settings_resolved`, hash of policy, sources) fit a governance and audit story. The SIEM mapping is relevant for a security company.
  - Privacy rules (no prompts by default, no raw bodies) matter because sessions may touch customer data. We must decide the flag policy before rollout.

## What this changes

- Cost questions stop being guesses: we can measure per-team and per-model spend and the cache share, then test one lever at a time.
- For article work on AI cost optimisation, this gives a primary source for "how to measure" the levers, to sit beside the cost-management page.
- Set a default: managed settings enable telemetry, pin the collector, keep content flags off, and set `OTEL_RESOURCE_ATTRIBUTES` for team and cost center.
- Do not treat the numbers as billing. Reconcile with provider invoices before reporting savings.
- Add a version floor to fleet policy (at least v2.1.274 for the managed-settings and raw-body features).

## Verdict

The documentation is accurate-sounding, detailed and honest about its limits (approximate cost, fragile joins, version gates). The technology is standard OpenTelemetry plus a useful agent-specific schema. Its gaps are outcome measurement, identity under API-key auth, and the beta tracing. A small pilot with one team, metrics plus a few events, a collector writing to our data lake, and a reconciliation against the real bill, would cost little and answer the cost questions.

**trial**
