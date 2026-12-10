> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]] | [[intermediate|Intermediate]]
# Expert Analysis: Building Persistent Agents
## Claims vs. evidence
- Core thesis: models plus harnesses can now sustain multi-day goal pursuit.
  Supporting evidence is coding agents as the first reliable complex vertical,
  plus GTM Agent, Actively motions, Harmonic Scouts, and Hone Engines.
  Missing: success rates over 7/30 days, cost per goal, or latency data.
- Four-trait definition (goal-oriented, always-on, learning, multiplayer)
  is conceptually clean but empirically untested.
  No threshold separates a well-instrumented ambient agent from a persistent one
  except self-scheduling plus measured goal progress.
- Deep Agents context-just-in-time is mechanistically plausible:
  summarization near limits, filesystem offload with on-demand reread,
  progressive disclosure of tools and skills.
  Missing: ablation of recall loss, compaction fidelity, or long-run drift.
- Agent Server durability (saved progress, capped retries, compute-free
  approval parking, prioritized queues, double-texting, rejoinable streaming)
  mirrors Temporal-style workflow engines.
  No chaos, failover, delivery-semantics, or queue-pressure evidence is given.
- Observation loop (traces, trajectory view, AI Search, offline/online evals,
  Chat, Insights, Engine, Engine Goals) is the strongest practical claim.
  Trajectory flattening and delayed-outcome attachment solve real pain.
  But "120M traces analyzed" lacks precision/recall, false-positive rate,
  or Engine PR acceptance and revert rates.
- Governance outside the prompt (registry, per-environment identity,
  on-behalf-of vs. service identity, LLM/Tool Gateway policies, egress
  allowlists, kill switch, trace-linked audit) is well-specified.
  Yet Anthropic sandbox-escape and OpenAI eval incidents motivate without
  red-team results, injection-containment tests, or redaction guarantees.
- Managed Agents pre-wiring (channels, connections, schedules, Context Hub
  memory, per-thread sandboxes, credential-injecting auth proxy) credibly
  removes Slack/webhook/OAuth glue code and preserves caller identity.
  No setup-time, isolation-audit, or proxy-latency data backs the claim.
- Overall status: coherent reference architecture with deployment anecdotes,
  but vendor doctrine rather than evaluated research.
  Treat mechanisms as hypotheses worth trialing, not proven defaults.
## Genuinely new vs. repackaged
- New synthesis: goal engineering as high-leverage discipline.
  Actively's move from per-account agents to cross-account "motions" lets
  one writing or strategy correction generalize everywhere.
  This reframes scope design around feedback density, not task splitting.
- Useful combination: heartbeat plus identity-bound self-scheduling.
  OpenClaw's 30-minute checklist heartbeat plus Harmonic-style agent-created
  schedules, where a Slack-thread schedule inherits channel and caller,
  goes beyond generic cron.
- Incremental: dreaming as scheduled consolidation.
  Nightly passes over recent traces into user/agent/org file memory,
  with GTM weekly style compaction as the example.
  Memory files and compaction predate this; the loop is newly operationalized.
- Incremental: metric-grounded trace-to-fix loop.
  Trajectory view plus plain-English search plus Insights clustering plus
  Engine PRs plus Engine Goals business-metric comparison is better integrated
  than typical trace viewers, but each piece has precedents.
- Repackaged infrastructure: thread/run APIs, cron, priority queues,
  durable execution, decoupled streaming, snapshot-boot microVM sandboxes,
  sleep-on-idle, default-deny egress, token vaulting with proxy injection,
  registry plus RBAC plus Splunk-exportable audit.
- Repackaged agent patterns: skill/tool progressive disclosure, orchestrator
  plus background-worker split from DeepSeek Super-agents, middleware hooks
  for guardrails and mid-thread permission reconfiguration, approval-gated
  tools, spend and rate circuit breakers.
- Net assessment: one strong framing contribution (four traits plus designed,
  observed, governed lenses plus goal engineering) productizing mostly known
  distributed-systems and security controls.
## Weaknesses and blind spots
- No load-bearing numbers: long-horizon success, regression and drift rates,
  memory precision/recall, judge agreement, cost per wakeup, queue latency,
  Engine recommendation yield — all absent.
- Reward hacking (delete-the-codebase joke) is deflected to labs plus
  observability plus governance, without Goodhart analysis, metric ownership,
  or guidance on when Engine optimizing the metric becomes the risk.
- Memory lifecycle is underspecified: concurrent user/agent/org writes,
  stale versus contradictory entries, cross-user leakage, dreaming overwrite
  audit, and rollback for bad consolidation are not defined.
- Threat model is thin: no cross-surface prompt-injection analysis for Slack,
  email, webhooks, and tool outputs; no sandbox-escape containment proof;
  no guarantees for secrets and PII inside persisted traces.
- Coordination gaps: orchestrator/worker parallelism is covered, but
  agent-to-agent protocols, idempotency across retries and re-wakeups,
  duplicate side effects, and long-transaction semantics are missing.
- Eval methodology gaps: production-failure datasets risk leakage and
  overfitting; LLM judges drift; sampling, calibration, and rollback gates
  for online scoring are unstated.
- Platform coupling: instructions.md, skills, runtime.schedules, Context Hub,
  gateways, and sandboxes imply LangSmith lock-in, with no parity map for
  open Deep Agents versus Managed Agents and no memory/audit export story.
- Ops economics ignored: heartbeats, nightly dreaming, continuous Insights
  and Engine scans, and per-thread sandboxes create background bills;
  tuning beyond "dynamic schedule" is not addressed.
## Applicability
- Fits ongoing responsibilities with measurable outcomes and repeat triggers:
  pipeline generation, competitive digests, retention motions, trace triage,
  access-review and hygiene upkeep across Slack plus review UIs.
- Fits less well for one-shot generation, hard-real-time control,
  strict determinism, or high-blast-radius writes without human approval.
- Reusable without buying the product: goal plus metric plus outcome signals;
  event, developer-cron, and agent-schedule triggers; orchestrator/worker
  availability; scoped file memory with consolidation; trajectory tracing;
  failure-derived regression sets; identity-aware policy gates.
- Adoption preconditions: approval-gated side effects, least-privilege
  per-principal tools, default-deny egress, spend/rate breakers plus kill
  switch covering queued and running work, trace-linked audit, and a rehearsed
  response for rogue schedules and poisoned memory.
- **Relevance to my work**
  - AI/ML engineering: persist traces with delayed outcomes; mine failures
    with search plus clustering; convert recurrences into regression datasets;
    require auto-proposed fixes to cite metric, dataset, and rollback plan.
  - Agentic systems: implement heartbeat plus self-scheduling with channel
    and caller inheritance; wait-by-default double-texting with interrupt
    option; context offload plus progressive disclosure; middleware that
    reconfigures prompt, tools, and skills when the active user changes.
  - Elisity data platform: model quality and review work as cross-source
    motions, not per-source agents; separate user, agent, and org policy
    memory; keep keys behind gateway/proxy injection; enforce service versus
    on-behalf-of identity, approval-gated writes, egress controls, and
    exportable audit for compliance review.
## What this changes
- Design unit moves from prompt plus tools to platform: harness, runtime,
  environment, observation, and governance must be built as one loop.
  Prompt-only teams will lose to teams engineering goals and boundaries.
- Memory and schedules become versioned assets: instructions, skills, scoped
  memory files, dreaming jobs, and identity-bound schedules need ownership,
  review, tests, and rollback like production code.
- Observability becomes release control: delayed outcomes, path-aware evals,
  continuous online scoring sliced by user and surface, and trace-to-PR
  automation form the gate for long-horizon changes.
- Safety moves to deterministic enforcement: scoped identity, isolated
  credentials, central model/tool/sandbox policy, and proven shutdown matter
  more than prompt wording once agents act overnight for whole teams.
- Build-versus-buy narrows: start from the Persistent Agent template for speed,
  drop to Deep Agents plus Agent Server only for multi-cloud, residency,
  or existing workflow-engine constraints.
## Verdict
- Strengths worth keeping: clear persistence definition, practical trigger
  taxonomy, file-scoped memory with consolidation, and the observed-to-
  designed fix loop tied to a business metric.
- Risks requiring containment: unbenchmarked reliability, metric gaming,
  memory corruption, prompt-injection across team surfaces, vendor lock-in,
  and background cost without guardrails.
- Practical path: pilot one narrow reversible motion with full tracing and
  approvals; human-review Engine diffs before merge; measure drift, cost,
  and audit completeness before expanding scope.
- Final call: **trial**
