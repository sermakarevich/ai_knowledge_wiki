> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Critical Analysis: FAME: QoS-aware Async Service Orchestration for Agentic Workflows

## Claims vs. evidence

- **Infra-cost claim (8–12× vs VMs, 43–106× vs managed runtimes):** evidenced on bursty
  ReAct summarization (bursts of 8/24/48 req/s, 180 s idle × 5) on AWS ap-south-1.
  Narrow but well-instrumented: Lambda + Step Functions vs EC2 c7i.* vs Bedrock AgentCore.
- **Total-cost honesty is a strength:** LLM tokens are 61–94% of total cost, so the same
  runs translate to only 8–43% overall savings (up to 66% / 9.3× on payload-heavy RS).
  The paper does not hide that infra wins are diluted by token spend.
- **Token claim (up to 88% input-token cut):** strongly evidenced (RS/P1: ~35.6k E / 33.3k N
  down to ~4.5–6k under M/C/MC). Mechanism is clear: Agent Memory + S3 handles replace
  repeated large tool-output insertion. Payload-light TauBench tasks gain little, which bounds it.
- **Timeout claim (SFN fails 3/10 Tabular-2022 Coder iterations, 2/3 Dog-Breed):** credible
  failure-mode evidence, not just cost modeling. AC completes but bills absurd waits
  (Coder 168 s useful over 6,810 s billed). The always-on-vs-suspend gap repeats per MCTS
  iteration, so it is structural, not one outlier.
- **DF-beats claim (3.64–4.24× agent, 2.67–8.23× orchestrator):** real but pricing-shaped.
  FAME checkpoints only 40 suspension nodes vs DF's every-node-plus-60-steps, and S3
  storage is 324× cheaper than DF storage in this regime. Change the price list and the
  ratio moves. The latency edge (52.3 s vs 136.7 s Tabular Coder) is partly replay
  overhead, partly implementation choice.
- **Scope admission:** fixed prompts, models (GPT-4o-mini short, Deepseek-V4-pro long),
  temperature 0, one region, 26 short tasks + 2 MLZero workloads. Service-execution
  behavior only — explicitly no agent-quality claim (§6.6). Trustworthy framing.

## Genuinely new vs. repackaged

- **Genuinely new: two-bridge suspend/resume.** Covering agent–tool *and* orchestrator–agent
  bridges together is the key insight — suspending only the Coder still leaves the
  orchestrator billable. Prior patterns (AgentX on Step Functions, DF durable replay)
  handle one level or replay everything.
- **Genuinely new: selective checkpointing with a checkpoint-required flag.** Checkpoint
  only at suspension boundaries via custom S3 CRUD backend instead of DF-style
  log-and-replay of every step. Fewer, larger checkpoints (3.4×/2.28× bigger) that are
  still 95–175× cheaper to store. A real systems contribution.
- **Genuinely new: memory as a systems primitive.** Client Memory vs Agent Memory vs
  actor-memory prompt, DynamoDB keyed by session:invocation id, 350 KB cap, STM/LTM split
  in Reflexion (MAX REFLECTIONS=3). Treats cross-turn state as infrastructure, not prompt lore.
- **Repackaged, well-applied:** FaaS-wrapping MCP servers, TTL caching under
  argument-derived keys, callback resume (Step Functions callbacks exist), role
  decomposition via LangGraph subgraphs. Singleton vs consolidated layouts are standard
  serverless sizing dressed in MCP language — useful quantification, not invention.
- **S3 handle passing** sits between: pointer-passing is old (cf. distributed futures),
  but applying it to prompt-payload reduction with measured 85% token cuts is a genuine
  transfer to the agentic setting.

## Weaknesses and blind spots

- **Manual long/short classification.** The async-vs-sync decision comes from a
  designer-written MCP service profile, not runtime profiling. Misclassification means
  timeouts (marked sync, runs long) or wasted checkpoint overhead (marked async, runs fast).
- **Caching is frequently useless.** RS MC 0/16 hits (AM already prevents repeats),
  TauBench and LiveMCPBench 0 hits, LA only ~18–20%. TTL caching helps only deterministic
  reuse; the headline token wins come from handles + memory, not the cache.
- **Payload-light and plan-fragile regressions.** TauBench T6 modestly worse under MC;
  LLM Compiler on LA suffers mis-referenced DAGs, executor failures, expensive replans —
  optimized configs sometimes slower than naive N. Optimizations assume good plans.
- **No fault tolerance despite "timeout-safe" branding.** Lost callbacks, storage outages,
  checkpoint corruption, adversarial MCP outputs are all punted to future work. Callbacks
  keyed for idempotent resume is the floor, not a reliability story.
- **Single-cloud, single-region, two long workloads.** All numbers are AWS ap-south-1
  pricing. Two MLE-Bench tasks (Tabular-2022, Dog-Breed) carry the entire long-running
  argument. No Azure/GCP, no cold-start-at-scale analysis, no multi-tenant noisy-neighbor data.
- **Untuned knobs presented as constants.** Loop limit 25, max replans 3, STM clearing
  policy, 350 KB injection cap, TTL values — no sensitivity analysis. Production behavior
  at the cap boundary is unknown.
- **Security/compliance silence.** S3 handles to tool outputs, DynamoDB-stored agent traces,
  callback FunctionUrls — no discussion of PII retention, tenant isolation, signed-handle
  expiry, or adversarial tool payload injection into resumed state.

## Applicability

- Transfers directly to any bursty, multi-turn, tool-heavy agent deployment on FaaS where
  LLM tokens dominate but idle-billing and timeouts hurt: research assistants, code agents
  with sandbox execution, data-analysis agents over large artifacts.
- Preconditions: externalizable state, large-but-referenceable tool outputs, and at least
  some deterministic or repeated tool calls. Payload-light chatbots gain nothing.
- The two-bridge pattern is the portable takeaway even without adopting FAME wholesale:
  every waiter in the chain (agent *and* orchestrator) must suspend, or savings leak.

**Relevance to my work**

- **AI/ML engineering:** adopt the cost-accounting split (LLM vs infra vs checkpoint ops)
  as a template — FAME shows infra optimization without token optimization is theater
  when tokens are 61–94% of spend. Handle-passing for large artifacts (datasets, model
  outputs) ports directly to training/eval pipelines.
- **Agentic systems:** the selective-checkpointing + NextNode-resume design is a concrete
  blueprint for long-running code/sandbox agents; the manual service-profile classifier is
  the part to improve first (runtime predictor over static labels).
- **Elisity data platform:** bursty multi-turn querying over large data artifacts matches
  FAME's sweet spot — S3-handle-style references instead of in-prompt payloads, DynamoDB-style
  cross-turn execution memory, and suspend/resume around long scans would cut both tokens
  and idle compute; but tenant isolation, handle expiry, and PII retention need solving
  before any of this touches customer data.

## What this changes

- Reframes agentic cost from **wait-duration billing to resume-operation billing** — the
  design goal becomes minimizing checkpoint/callback/restore ops, not faster waiting.
- Establishes that **orchestrator suspension is non-optional**: single-level async is a
  half-fix that leaves the orchestrator meter running. Future durable-agent frameworks
  should checkpoint at every wait boundary by default.
- Proves **prompt payload is an infrastructure problem**: 85% of input tokens were
  re-transported tool outputs, fixable with references rather than bigger context windows.
- Sets a comparison template (VM / managed runtime / sync FaaS / durable FaaS / selective
  async) that subsequent agentic-runtime papers will have to beat rather than ignore.

## Verdict

FAME's measurements are narrow (one region, two long workloads, fixed prompts) and its
fault-tolerance story is openly missing, so wholesale adoption is premature. But the
two-bridge suspend/resume pattern, selective checkpointing, and handle-passing token
economics are well-evidenced, honestly scoped, and directly portable to bursty
tool-heavy agents. Pilot the patterns on a metered workload; do not replatform onto it.

**trial**
