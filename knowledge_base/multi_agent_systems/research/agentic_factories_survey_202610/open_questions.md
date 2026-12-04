# Open questions — Agentic factories survey (multi_agent_systems)

Seed for the next run: a re-run may add a sub-topic per question.
Scope: workflow and graph orchestration substrates of any kind.
Out of scope: coder harnesses and coding-agent scaffolds.

## 01 — Agentic factories: multi-agent orchestration frameworks and production systems

### 1. Which fully autonomous multi-step agentic workflows run in production today with measured business outcomes, and what do they share?
Why it matters: Focus part (1) asks which production-grade applications actually work today and where the field stands; the digests cite Anthropic's orchestrator-worker gains, 419 ZenML cases, and AgentOrchestra benchmarks but no consolidated inventory of live autonomous deployments with outcomes. No source answers this inventory question.

### 2. When does supervisor-agent / orchestrator-worker decomposition pay off versus a single agent, once token, latency, and ops cost are counted?
Why it matters: Focus parts (1) and (3) need the production-viability threshold; digests agree parallelism buys breadth at steep cost (~15x tokens, 8.5x in VMAO) but give no decision rule for when decomposition is justified. No source answers the threshold.

### 3. How do open-source orchestration frameworks compare on retries, recovery, and durable execution guarantees under crashes, restarts, and rate limits?
Why it matters: Focus part (2) explicitly requires retries/recovery comparison; digests list mechanisms (checkpoints, sessions, broker/SQL persistence, OTP supervision) without a head-to-head guarantee comparison. No source answers this comparison.

### 4. How do frameworks compare on state ownership and persistence (caller-owned replay vs SDK sessions vs broker/SQL vs OTP process state) for auditability and resume?
Why it matters: Focus part (2) requires state comparison; digests name the differing state models but do not evaluate which supports auditable, resumable production runs. No source answers this evaluation.

### 5. What is the maintenance and maturity status of enterprise hosting paths (deprecated event-mesh hosting vs multi-language production substrates vs commercial deployment planes)?
Why it matters: Focus part (2) needs a usable framework landscape; digests note Solace Agent Mesh is deprecated/read-only and CrewAI/Microsoft offer deployment planes, but give no consolidated maturity/deprecation map. No source answers it.

## 02 — Dynamic graph orchestration: graph runtimes, DAG replanning and workflow optimisation

### 6. How do graph runtimes compare on scheduling and triggering (cron, webhooks, events, human gates, sub-graph invocation) for fully autonomous operation?
Why it matters: Focus part (2) explicitly requires scheduling/triggering comparison; digests cover graph definition and HITL interrupts but almost no systematic trigger/scheduler coverage. No source answers this comparison.

### 7. Online DAG replanning during execution versus offline workflow search before deployment: which wins on quality, cost, and operational complexity, and when should they be combined?
Why it matters: Focus parts (2) and (3) need the replanning pattern guidance; digests treat VMAO/Flow-paper live mutation and AFlow/EvoAgentX offline search as separate lines with no direct comparison or combination rule. No source answers this trade-off.

### 8. Who should propose the task graph — hand-authored, natural-language-compiled, or search-discovered — and how does each choice affect reliability and maintainability?
Why it matters: Focus parts (2) and (3) need end-to-end authoring patterns; digests note the three authoring modes (hand-authored LangGraph/Burr, VibeGraph intent compilation, AFlow/EvoAgentX search) without reliability/maintenance comparison. No source answers it.

### 9. What do durable checkpoint backends (Postgres/SQLite/Redis/Mongo/JDBC) cost in latency, throughput, and operational burden relative to ephemeral in-process state?
Why it matters: Focus part (2) requires state and recovery comparison at production scale; digests state in-memory checkpointers lose state on restart and durable backends are required, but give no measured backend trade-off. No source answers this measurement.

### 10. Do completeness and benchmark gains from dynamic graphs (4.2 vs 3.1 completeness, 93% success, HotPotQA/MBPP/MATH/GAIA lifts) generalize beyond small query sets, single model families, and completeness judges?
Why it matters: Focus part (1) asks where the field really stands; digests flag modest query sets, single model families, and completeness-rather-than-accuracy judging as evidence limits. No source answers the generalization question.

## 03 — Autonomous workflow automation: durable engines, platforms and governed execution

### 11. Which recurring end-to-end patterns do practitioners use to run agentic workflows from trigger to side effect (approvals, idempotency, audit trails, caching, payload reduction)?
Why it matters: Focus part (3) asks for recurring practitioner patterns for running workflows end-to-end; digests list the ingredients (HITL gates, idempotent retries, event logs, caching) but no consolidated pattern catalog. No source answers this catalog.

### 12. How do platforms compare on evals and observability (tracing, replay/time-travel, run inspection, benchmark harnesses) for autonomous multi-step graphs?
Why it matters: Focus part (2) explicitly requires evals/observability comparison; digests mention tracing, time-travel, and tracking UIs per system without a head-to-head comparison. No source answers this comparison.

### 13. Where should governance live — compile-time verification (types, contracts, proofs, frozen IR) versus runtime platform controls (RBAC, isolation, rate limits, audit) — for fully autonomous operation?
Why it matters: Focus parts (1) and (2) need the autonomy-safety frontier; digests frame this as the central divergence (POLARIS/GraphFlow vs Conductor/Flyte/CAIPE vs Julep) with no resolution or selection guidance. No source answers it.

### 14. How much autonomy should a production workflow permit (pre-approved plan selection vs bounded agent loops vs agents-as-tasks), and what guardrails make each level shippable?
Why it matters: Focus parts (1) and (3) need actionable autonomy levels for automating operational and personal routines; digests describe the spectrum but give no shippability criteria per level. No source answers this guidance.

### 15. What does autonomous workflow automation cost at scale across substrates (serverless/FaaS vs Kubernetes CRDs vs JVM services vs self-hosted Python/Go), and which optimizations actually move cost/latency?
Why it matters: Focus parts (1) and (2) need production economics; digests cite isolated numbers (FAME 8–43% savings, 3–8x on long workloads, sub-100ms orchestration overhead) with no cross-substrate comparison. No source answers this comparison.

### 16. What blocks interoperability across the fragmented workflow/graph substrate landscape (workflow modes, protocols, data formats), and which convergence paths are viable?
Why it matters: Focus part (2) needs the substrate landscape as a whole; the survey digest explicitly diagnoses no shared standard blocking interoperability, with no evaluated convergence path. No source answers the path forward.
