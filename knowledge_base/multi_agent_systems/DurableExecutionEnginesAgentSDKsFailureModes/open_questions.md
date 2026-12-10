# Open questions — multi_agent_systems research 2026-10-10

Seed for the next run: each question below is unanswered by the current digests. A re-run may add one sub-topic per question.

Focus for all questions: extend the 2026-10-08 agentic factories survey with the sources it missed, for engineers building fully autonomous multi-step agent workflows with dynamic task graphs — durable execution engines, uncovered agent SDKs/frameworks, and measured failure modes and evaluations with numbers. Coding-agent orchestrators (Gas Town, claude-swarm) are already in the knowledge base and must not be re-collected.

## Questions

1. What do DBOS workflows offer for state persistence, retries, crash recovery, scheduling/triggering, and human approval steps, and what does it cost to operate self-hosted vs. hosted?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: DBOS is named in the focus as a durable execution engine for agent workflows but appears in no digest source table; without it the engine comparison has a named gap.

2. What does n8n offer for state persistence, retries, crash recovery, scheduling/triggering, and human approval steps for agent workflows, and what does it cost to operate self-hosted vs. cloud?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: n8n is named in the focus as a workflow runtime for agent workflows but appears in no digest source table; without it the survey cannot advise teams choosing between code-first durable engines and low-code workflow runtimes.

3. Which of the covered engines (Temporal, Inngest, Restate, Hatchet, Prefect, Dagster, Airflow) support first-class human approval steps (pause for review, approve/reject/resume with audit), and how does each implement it?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: The digest documents suspension primitives (sleep, waitForEvent, pause_flow_run) but no source answers human-approval semantics; autonomous multi-step workflows need approval gates before irreversible actions, so this is a blocking selection criterion.

4. What does it cost to operate each covered engine in production (hosted pricing per run/step/seat plus self-hosted infra and store costs), and are there vendor engineering posts with measured numbers?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: The digest notes operability loops and Postgres-backed defaults but cites only repo-stated defaults and load-test configs with no cross-engine cost experiment; engineers cannot choose a runtime without operating-cost evidence, which the focus explicitly requires.

5. Which of the covered engines support fully dynamic task graphs (tasks spawned at runtime by agent decisions, including cycles and conditional fan-out) versus static or asset-defined graphs, and what are the limits?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: The focus targets dynamic task graphs, while the digest describes static code-defined DAGs (Airflow), asset graphs (Dagster), and step functions; without a dynamic-graph answer the survey cannot say which engines fit autonomous agents.

6. What execution and delivery guarantees does each covered engine provide for agent steps (at-least-once vs. exactly-once, idempotency requirements, dedup windows) after a crash?
   - Sub-topic: 01-durable_execution_engines
   - Why it matters: The digest establishes resume-without-redo in general and exactly-once only for Restate; crash-recovery guarantees for the other six are unanswered, and agents with side effects need them to avoid double tool calls.

7. What are Microsoft Magentic-One's orchestration model, state handling, retry policy, and built-in evals/observability, and what is its status relative to frozen AutoGen and its successor?
   - Sub-topic: 02-agent_sdks_and_frameworks
   - Why it matters: Magentic-One is named in the focus but appears in no digest; the digest only establishes AutoGen's frozen maintenance-mode status, so the Microsoft multi-agent path has no actionable successor answer.

8. What are Google ADK's orchestration model, state/session handling, retry policy, and built-in evals/observability?
   - Sub-topic: 02-agent_sdks_and_frameworks
   - Why it matters: Google ADK is named in the focus but its digest entry was skipped at verification and contributes no evidence; without it a major vendor SDK is missing from the typed-loop vs. platform comparison.

9. What are Letta's orchestration model, state/memory handling, retry policy, and built-in evals/observability for long-running stateful agents?
   - Sub-topic: 02-agent_sdks_and_frameworks
   - Why it matters: Letta is named in the focus but appears in no digest; stateful long-running agents are its claimed niche and the digest's session/memory discussion has no Letta evidence.

10. What are CAMEL's orchestration model, state handling, retry policy, and built-in evals/observability for role-play multi-agent runs?
    - Sub-topic: 02-agent_sdks_and_frameworks
    - Why it matters: CAMEL is named in the focus but appears in no digest; without it the survey lacks the role-play orchestration point in the orchestration-model comparison.

11. What are MetaGPT's orchestration model, state handling, retry policy, and built-in evals/observability (e.g., SOP-driven multi-agent collaboration)?
    - Sub-topic: 02-agent_sdks_and_frameworks
    - Why it matters: MetaGPT is named in the focus but appears in no digest; without it the survey lacks the SOP/procedure-driven orchestration point alongside AutoGen teams and Mastra workflow graphs.

12. What study with measured numbers reports end-to-end reliability or success rates of multi-step autonomous agent runs in production (task success vs. steps, horizons, or workflow length)?
    - Sub-topic: 03-failure_modes_and_evals
    - Why it matters: The digests report attribution accuracy and repair lifts on annotated failure datasets but no production success-rate baseline; engineers cannot size retries, approvals, or staffing without a reliability number, which the focus explicitly requires.

13. What study with measured numbers reports cost multipliers of multi-step autonomous runs (tokens, latency, or dollars per successful task vs. single-step or vs. failed/repaired runs)?
    - Sub-topic: 03-failure_modes_and_evals
    - Why it matters: The digests report only a ~9x token-cost note for a hybrid judge and annotation hours, with no run-cost multiplier; operating budgets for autonomous workflows need cost-per-success evidence, which the focus explicitly requires.

14. What evidence with numbers compares failure-mode distributions or attribution difficulty between platform-orchestrated workflows (e.g., Dify/Coze in AgentFail) and code-first multi-agent frameworks (e.g., AutoGen-style teams)?
    - Sub-topic: 03-failure_modes_and_evals
    - Why it matters: The digest warns its three datasets (AgentFail, Who&When, TRAIL) are not directly comparable and repair demos differ in mechanism and scale; without a bridging comparison the survey cannot transfer failure-mode findings to engineers choosing a platform vs. a framework.
