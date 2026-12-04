> [[index|Wiki]] | [[summary|Summary]]

# AutoGen vs. CrewAI vs. LangGraph vs. OpenAI AI Agents Framework | Galileo — Digest

## 1. [[wiki/01-autogen-vs-crewai-vs-langgraph-vs-openai-overview|AutoGen vs. CrewAI vs. LangGraph vs. OpenAI Multi-Agents Framework — Overview]]

**In one sentence:** Framework choice determines guardrails risk and engineering reality because AutoGen orchestrates via structured multi-agent conversation, CrewAI via role-based crews with shared context, LangGraph via stateful checkpointed graphs, and OpenAI's Agent SDK via lightweight tool-centric handoffs, diverging across communication, memory, error recovery, scalability, observability, and use-case fit.

## Key points

- Framework choice defines how agents communicate, remember, recover from errors, and expose inner workings, directly affecting debugging difficulty, scalability ceilings, and catastrophic-failure risk.
- AutoGen uses structured turn-taking (writer, critic, executor posting messages and reacting), enabling iterative refinement loops that shine in code generation with planner/coder/critic/safeguard roles.
- CrewAI uses hierarchy where a manager delegates scoped tasks to specialists and aggregates results, with per-role isolated context plus a shared crew store (often local SQLite) and task-level error boundaries.
- LangGraph models every step as a node in a directed/cyclical graph with explicit edges, a serializable mutable state object, checkpointing, deterministic replay/rollback, parallel fan-out/fan-in, and error edges.
- OpenAI's Agent SDK is minimalist and tool-centric — agents call shared functions and hand off context, with automatic thread history, simple function-call retries/auto-fallback, and cloud-native queued scaling — favoring speed over deep orchestration.
- Recovery differs deterministically: LangGraph offers granular partial restarts/rollback, CrewAI offers pragmatic isolation/reassignment without full-crew restart, AutoGen offers flexible conversational retries prone to cascading loops, OpenAI offers simple retries without built-in rollback.
- Observability differs in depth: LangGraph pairs state-transition logs with visual graph traces and Langfuse step-level telemetry with input/output diffs; CrewAI timestamps per-role timelines; AutoGen logs every turn but multi-threaded sessions overwhelm logs; OpenAI exposes usage analytics, token counts, and snapshots with limited step granularity.

## 2. [[wiki/02-openai-agents-framework-rapid-prototyping|Leverage OpenAI Agents Framework for Rapid Prototyping]]

**In one sentence:** Choose OpenAI's agents framework when development velocity and integrated capabilities matter more than deep customization, using its turnkey tools to reach a functional prototype in hours and pairing it with Galileo for production monitoring — while accepting vendor lock-in and limited orchestration hooks for complex logic.

## Key points

- Select OpenAI's SDK when development velocity and integrated capabilities outweigh the need for deep customization.
- The platform provides turnkey tool calling, retrieval, and code interpretation, so teams often move from idea to functional prototype in hours.
- Side-by-side technical reviews describe it as the most lightweight option, ideal for MVPs and straightforward assistants where orchestration complexity stays low.
- Typical fits are knowledge-base chatbots, simple BI copilots, or voice assistants where OpenAI's managed scaling handles rate limits automatically.
- Production use still requires additional monitoring beyond OpenAI's built-in analytics, which Galileo provides via advanced evaluation and comprehensive quality assurance that catches issues before they reach end users.
- Pairing OpenAI's speed with Galileo's oversight balances time-to-market with the monitoring needed for production confidence.
- Trade-off to watch: vendor lock-in and limited orchestration hooks surface once exotic branching logic or external memory guarantees are needed.

## The argument in five moves

1. Framework choice is a guardrails decision, defining how agents communicate, remember, recover, and expose inner workings — and thus debugging difficulty, scalability ceilings, and catastrophic-failure risk.
2. The four philosophies diverge sharply: AutoGen as structured multi-agent conversation with iterative refinement, CrewAI as role-based hierarchy with shared context, LangGraph as stateful checkpointed graph, OpenAI Agent SDK as lightweight tool-centric handoffs.
3. That divergence plays out across memory and recovery: transcript vs. per-role plus shared store vs. serializable state with replay vs. automatic threads, and conversational retries vs. task isolation vs. error edges with rollback vs. simple retries.
4. It plays out again across scale and observability: per-process conversations vs. crew-level pooling vs. parallel fan-out/fan-in vs. cloud-native queuing, and raw turn logs vs. per-role timelines vs. graph traces with step telemetry vs. usage analytics.
5. Selection follows fit: AutoGen for collaborative negotiation workflows, CrewAI for structured team-based automation, LangGraph for predictable auditable state machines.
6. OpenAI's SDK is for speed-first rapid prototyping — turnkey tools to prototype in hours for chatbots, BI copilots, and voice assistants — accepting vendor lock-in and limited orchestration hooks, and pairing with Galileo for production evaluation and monitoring.
