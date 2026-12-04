# Agreements — multi_agent_systems 2026-10-10

Scope: only claims supported by two or more independent sources among the 14 succeeded sources in this round. Source links are relative to this file.

## Persisted, resumable run state is required to survive failures

Backed by [[../../Temporal/summary|Temporal]], [[../../Restate/summary|Restate]], [[../../Inngest/summary|Inngest]], [[../../Hatchet/summary|Hatchet]], [[../../Dagster/summary|Dagster]], [[../../Prefect/summary|Prefect]], [[../../ApacheAirflow/summary|Airflow]], [[../../ClaudeAgentSdkPython/summary|ClaudeAgentSdk]], [[../../MicrosoftAutogen/summary|AutoGen]], [[../../PydanticAi/summary|PydanticAI]], [[../../Mastra/summary|Mastra]].

What each shows: Temporal persists event-sourced `WorkflowMutableState` and CHASM trees; Restate persists invocation journals with K/V state in RocksDB behind Bifrost; Inngest persists per-`step.run` outputs so retries resume from the last completed step; Hatchet persists full task history; Dagster/Prefect/Airflow persist run/event stores; Claude SDK persists transcripts plus store-backed resume; AutoGen persists team/run/session state; Pydantic AI persists message history, harness stores and durable-engine journals; Mastra persists suspend/resume execution in storage.

Strength: strongest in this round — 11 independent repo code analyses with file-and-line grounding. They did not measure the same metric; agreement is structural (every runtime stores progress outside process memory), not a benchmark number.

Holds: for any workflow expected to survive crashes, deploys, or long waits, regardless of substrate (history, journal, step outputs, run tables).

## Durability means persisted progress plus deterministic resume and bounded retries

Backed by [[../../Temporal/summary|Temporal]], [[../../Restate/summary|Restate]], [[../../Inngest/summary|Inngest]], [[../../Hatchet/summary|Hatchet]].

What each shows: Temporal replays event-sourced history; Restate replays journals without re-executing completed steps; Inngest resumes from the last completed `step.run`; Hatchet retries with backoff without redoing completed work. All treat ephemeral queues without post-execution history as insufficient.

Strength: strong — 4 independent repo analyses converging on the same definition from different substrates (history vs journal vs step memoization vs queue+OLAP facts). No cross-engine experiment; definitional agreement, not a measured comparison.

Holds: in controlled code-analysis setting; for crash recovery and retry semantics, not for throughput or cost claims.

## Architecture converges on SDK authoring plus server scheduler/dispatcher plus durable store plus UI/API

Backed by [[../../Temporal/summary|Temporal]], [[../../Restate/summary|Restate]], [[../../Inngest/summary|Inngest]], [[../../Hatchet/summary|Hatchet]], [[../../Dagster/summary|Dagster]], [[../../Prefect/summary|Prefect]], [[../../ApacheAirflow/summary|Airflow]].

What each shows: Hatchet SDKs plus scheduler/dispatcher over Postgres; Temporal SDK workers plus frontend/history/matching/worker services over Cassandra/SQL/Elasticsearch; Inngest SDK apps plus Event API/Runner/Queue/Executor over Redis/SQLite/Postgres; Restate SDK endpoints plus ingress/partitions/invoker over RocksDB/Bifrost; Dagster code server plus daemon plus GraphQL UI over Postgres; Prefect `@flow`/`@task` plus FastAPI server plus workers/pools; Airflow DAG authoring plus scheduler plus three executors plus metastore plus API server/UI.

Strength: strong — 7 independent repo analyses. Structural convergence only; trigger and dispatch mechanisms differ (long-poll, partition streams, HTTPS step functions, gRPC, subprocess isolation).

Holds: for self-hostable production deployments with a local dev server; in controlled repo-structure evidence, not from operational benchmarks.

## Core workflow runtimes call no LLM on the hot path

Backed by [[../../Temporal/summary|Temporal]], [[../../Restate/summary|Restate]], [[../../Inngest/summary|Inngest]], [[../../Hatchet/summary|Hatchet]], [[../../Dagster/summary|Dagster]], [[../../Prefect/summary|Prefect]], [[../../ApacheAirflow/summary|Airflow]].

What each shows: Hatchet ships only mock LLM examples and MCP tool adapters; Temporal reports no model providers or inference calls; Inngest has only optional AI opcodes plus offline price data; Restate treats LLM calls as ordinary journaled SDK side effects; Dagster, Prefect, and Airflow confine model calls to optional integration/provider packages.

Strength: strong — 7 independent repo analyses, each with explicit no-LLM-on-hot-path evidence. Agreement is about absence in runtime code, not about agent capability.

Holds: for the OSS runtime as shipped; once user code or optional integrations are added, model calls occur in user space.

## Flow control and scheduling share one vocabulary: retries, backoff, concurrency, rate limits, priority, cron/sensor triggers

Backed by [[../../Hatchet/summary|Hatchet]], [[../../Inngest/summary|Inngest]], [[../../Prefect/summary|Prefect]], [[../../ApacheAirflow/summary|Airflow]].

What each shows: Hatchet exposes retries/backoff/concurrency/rate-limits/worker-labels/slots; Inngest exposes concurrency/throttle/debounce/rate-limit/priority/singleton/batch; Prefect exposes retries/caching/schedules/concurrency limits via deployments and work pools; Airflow exposes retries/timetables/pools over three executors.

Strength: moderate-strong — 4 independent repo analyses with overlapping named controls. They did not measure identical limits or throughput; ceilings cited (e.g. payload/time caps, 10k tasks/s load-test config) are repo-stated defaults, not independently benchmarked.

Holds: for queue admission and dispatch policy in production operation; specific knobs and defaults differ per engine.

## Long waits and suspension are first-class, not polling loops

Backed by [[../../Restate/summary|Restate]], [[../../Inngest/summary|Inngest]], [[../../Hatchet/summary|Hatchet]], [[../../Prefect/summary|Prefect]], [[../../Mastra/summary|Mastra]].

What each shows: Restate suspends on durable promises/timers via suspension futures; Inngest supports `sleep`/`waitForEvent`/debounce with unbounded waits; Hatchet supports durable sleep/event-wait tasks with eviction; Prefect supports `pause_flow_run`/suspend with resume; Mastra persists suspend/resume execution in storage with approval-resume routes.

Strength: moderate — 5 independent repo analyses converging on suspend/resume as a primitive. Mechanisms differ (journal await-points vs step opcodes vs flow-run pause vs workflow snapshots).

Holds: for human-approval steps, event waits, and multi-day timers; in controlled repo evidence, not from latency measurements.

## An agent is a loop over model calls, tool calls, and validation/retry until a stopping condition

Backed by [[../../ClaudeAgentSdkPython/summary|ClaudeAgentSdk]], [[../../MicrosoftAutogen/summary|AutoGen]], [[../../PydanticAi/summary|PydanticAI]], [[../../Mastra/summary|Mastra]].

What each shows: Claude SDK drives CLI turns through typed messages with hooks/permissions; AutoGen sequences group-chat turns under composable termination conditions; Pydantic AI runs a graph loop (model request, tool calls, output validation) until `EndStrategy`; Mastra runs `Agent` generate/stream loops plus explicit workflow graphs with suspend/resume.

Strength: moderate — 4 independent repo analyses with distinct entry points (`query()`/`ClaudeSDKClient`, `Team.run`, `run()`/`run_stream()`/`iter()`, `generate()`/`stream()`). Agreement is on loop structure, not on orchestration topology.

Holds: for tool-using single- and multi-agent runs in these SDKs; orchestration (pub-sub teams vs workflow graphs vs subprocess protocol) differs.

## Tools use typed schemas with MCP as the common interop surface, plus permission/approval hooks

Backed by [[../../ClaudeAgentSdkPython/summary|ClaudeAgentSdk]], [[../../MicrosoftAutogen/summary|AutoGen]], [[../../PydanticAi/summary|PydanticAI]], [[../../Mastra/summary|Mastra]], [[../../Hatchet/summary|Hatchet]].

What each shows: Claude SDK exposes in-process SDK MCP servers, hooks, and permission verdicts; AutoGen exposes MCP workbenches and `AgentTool` delegation; Pydantic AI exposes composable toolsets with approval/deferral and harness `Coder`/`FileSystem`/`Shell` with deny-lists; Mastra exposes ACP tool wrappers plus approval-resume chat routes; Hatchet ships MCP tool adapters exposing workflows as tools.

Strength: moderate — 5 independent repo analyses. All name MCP explicitly, but roles differ (in-process tools vs workbench vs adapters vs wrappers).

Holds: for tool exposure and human-in-the-loop gating in agent runs; in controlled repo evidence, not from adoption or reliability numbers.

## Evaluation and observability are built into agent frameworks, not an afterthought

Backed by [[../../MicrosoftAutogen/summary|AutoGen]], [[../../PydanticAi/summary|PydanticAI]], [[../../Mastra/summary|Mastra]].

What each shows: AutoGen ships Bench plus Studio run/session stores; Pydantic AI ships eval datasets/cases with VCR cassettes plus Logfire/OTel tracing; Mastra ships eval scorers plus an observability bus with vendor exporters. The Claude SDK is the agreed exception, relying on mocked unit tests plus credential-gated live e2e.

Strength: moderate-weak — 3 independent repo analyses agreeing that evals plus tracing ship in-framework. Test doubles differ (replay clients vs VCR cassettes vs contract suites), and no common metric is measured.

Holds: for framework-level shipping posture (Python and TypeScript agent frameworks); does not extend to the narrow CLI-coupled SDK binding.

## Agentic failures are systemic and non-local: symptom location is a poor proxy for root cause

Backed by [[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]], [[../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]], [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]].

What each shows: AgentFail finds LLM/Agent reasoning nodes are over half of root causes, 32% surface away from origin, over 10% propagate more than 40% of workflow length; WhoWhen formalizes the earliest counterfactually decisive agent-step and shows judges confusing downstream symptoms with upstream causes; the causal paper traces symptoms back to upstream pathogens via performance causal inversion.

Strength: moderate — 3 independent papers with different substrates (307 Dify/Coze trajectories vs 184 failures across 127 systems vs WhoWhen plus TRAIL). Numbers are not directly comparable, but the non-locality pattern recurs in every dataset.

Holds: in controlled annotated failure datasets (platform workflows and LLM multi-agent logs); not a production incident rate.

## Plain LLM-judge attribution is weak on exact step localization, especially on long trajectories

Backed by [[../../WhichAgentCausesTaskFailuresAndWhenOnAutomatedFailureAttributionOfLlmMultiAgentSystems/summary|WhoWhen]], [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]], [[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]].

What each shows: WhoWhen reports best judge at ~53.5% agent-level but only ~14.2% step-level (down to ~8.77% on hand-crafted decisive steps), degrading toward zero on long logs, with stronger reasoning models alone not fixing it; the causal paper reports judge step accuracy ~17.1% on WhoWhen and ~18.3% joint on TRAIL; AgentFail reports one-shot attribution at 46.3% without verification.

Strength: moderate — 3 independent paper evaluations reusing the WhoWhen substrate in two of three cases, so not fully independent samples; consistent direction (judges fail at exact when-localization) across methods, models, and context lengths.

Holds: in controlled attribution benchmarks with expert-annotated decisive steps; for exact-step accuracy, not for coarse agent-level or dataset-level aggregates where judges do better.

## Counterfactual re-rollout verification beats one-shot correlation/judge attribution

Backed by [[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]], [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]].

What each shows: AgentFail rises from 46.3% to 65.8% attribution with counterfactual re-rollout verification (corrected candidate outputs, rest held fixed); the causal pipeline's counterfactual validation plus inversion/Shapley/deconfounding reaches 18.2% vs 7.02% step accuracy on long hand-crafted trajectories and 44.6%/14.3% on TRAIL GAIA/SWE-Bench, with ablations confirming each component (p < 0.05).

Strength: moderate-weak — 2 independent papers, different verification implementations and different accuracy definitions/splits; shared causal definition (earliest fix-flips-outcome step) but no head-to-head on one dataset.

Holds: in controlled benchmark re-execution with oracle corrections; assumes re-runnable trajectories and, for the causal method, acyclicity plus Markov/faithfulness/contextual-sufficiency.

## More complete diagnostic guidance monotonically improves repair and reduces new-failure risk

Backed by [[../../DemystifyingTheLifecycleOfFailuresInPlatformOrchestratedAgenticWorkflows/summary|AgentFail]], [[../../AutomaticFailureAttributionAndCriticalStepPredictionMethodForMultiAgentSystemsBasedOnCausalInference/summary|CausalAttribution]].

What each shows: AgentFail repair success goes 16.3% (13.9% new failures) with neither location nor root cause, to 34.9% with location only, to 66.8% (2.8% new failures) with both, via a four-expert analyst/architect/implementer/validator team; the causal paper's GPT-4o optimizer re-executing 50 trajectories lifts success from 15.4% to 37.8% with its root-cause report.

Strength: weak-moderate — 2 independent papers with different repair mechanisms and scales (full-team repair over AgentFail vs 50-trajectory optimizer demo), so the two gains must not be read as head-to-head; agreement is directional (location plus semantic cause beats location alone beats neither).

Holds: in controlled closed-loop repair demos on annotated failure sets; deterministic code/template nodes repair trivially while LLM/agent and tool-integration nodes remain high-risk.
