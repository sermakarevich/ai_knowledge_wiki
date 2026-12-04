> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Code-First Evaluation Strategy from Day 1 (monday Service + LangSmith)
**In one sentence:** monday Service made evaluation a Day 0 requirement for its LangGraph-based ReAct service agents, building a dual-layer offline ("safety net") plus online ("monitor") framework with evals as version-controlled code that cut feedback loops 8.7x (162s to 18s).
## Key points
- monday Service is an AI-native Enterprise Service Management platform whose AI service workforce is a customizable, LangGraph-based ReAct agent that resolves inquiries using customers' own KB articles and tools.
- The team treated evaluation as a "Day 0 requirement" rather than a last-mile check, embedding evals into development before Alpha users found gaps.
- ReAct autonomy creates cascade risk: each reasoning step depends on the last, so a minor prompt or tool-call deviation can cascade into a significantly different and potentially incorrect outcome.
- The strategy has two pillars: Offline Evaluations ("The Safety Net") as unit-test-like golden-dataset checks, and Online Evaluations ("The Monitor") for continuous end-to-end business quality (e.g. Automated Resolution and Containment rates).
- The first offline suite used ~30 real sanitized resolved IT tickets (Access & Identity, VPN/connectivity, Device/OS support) with deterministic smoke checks plus off-the-shelf OpenEvals Correctness LLM-as-judge.
- Offline checks expanded from one correctness score to KB grounding/citations, conflict handling, guardrails, KB usage timing, and guardrail ordering, using LangSmith prebuilt checks, OpenEvals, and AgentEvals trajectory judges.
- The offline layer runs on the LangSmith Vitest integration, where every CI run logs as a distinct LangSmith experiment and each test suite functions as a dataset.
- Parallelizing with Vitest `pool:'forks'` (CPU-bound, one dataset shard per test file) plus `ls.describe.concurrent` (I/O-bound LLM latency overlap) cut 20-ticket runs from 162.35s sequential to 18.60s (8.7x faster).
---
## Context: monday Service AI workforce
**Covers:** article header through agent description

monday Service is "an AI Native Enterprise Service Management (ESM) platform designed to automate and resolve inquiries across all service departments," with "a workforce of customizable, role-based AI agents that take the ticket load off human reps."

> "Many teams treat evaluation as a last-mile check, but we made it a Day 0 requirement."

> "This article shows you how we built an evals-driven development framework to catch AI quality issues before our users do."

Guest post credit (verbatim): "[This is a guest post from our friends at Monday.com driving eval strategy for their customer-facing AI service agents, led by Gal Ben Arieh (Group Tech Lead). Thank you for your contribution!]"

Article byline: The LangChain Team, February 18, 2026, 10 min.

What the team says it achieved:
- "Speed: 8.7x faster evaluation feedback loops (from 162 seconds to 18 seconds)."
- "Coverage: Comprehensive testing across hundreds of examples in minutes instead of hours."
- "Agent observability: Real-time, end-to-end quality monitoring on production traces, using Multi-Turn Evaluators."
- "Evals as code: Evaluation logic managed as version-controlled production code with GitOps-style CI/CD deployment."

Agent definition: "AI service workforce is a customizable, LangGraph-based, ReAct agent, designed to automate and resolve inquiries across any enterprise service management use case," applicable to "IT, HR, or Legal," where "customers can tailor the agent to drive execution within any service department, by utilizing their own KB articles and tools."

Risk statement: "the very autonomy that makes ReAct agents so powerful, also introduces a unique challenge: because each step of the reasoning chain depends on the last, a minor deviation in a prompt or a tool-call result can cascade into a significantly different— and potentially incorrect— outcome."

## The Two Pillars of Evaluations
**Covers:** "The Two Pillars of Evaluations" section

> "Through our research into agent evaluation best practices, we quickly realized that dual-layered approach is necessary:"

- Offline Evaluations — "The Safety Net": "Acting somewhat like a unit-testing layer, runs the agent against curated 'golden datasets'. Tests both core logic (e.g., groundedness, retrieval accuracy, tool-calling) and specific edge cases (e.g., KB article conflict or priority resolution)," and "helps to ensure that a simple prompt tweak doesn't inadvertently break the agent's ability to handle other tasks."
- Online Evaluations — "The Monitor" (Continuous Quality): "handles the ongoing collection, analysis, and enhancement of the agent's performance from an end-to-end business perspective. By utilizing online evaluation pipelines, we track and refine business signals (e.g. Automated Resolution and Containment rates), ensuring in real time that the agent's performance in the wild."

## Pillar A: Offline Evaluations — "The Safety Net"
**Covers:** Pillar A through benchmark table

Design starting point (verbatim framing): "Before writing a single evaluation, we needed to answer a fundamental question: What should we actually evaluate? The challenge wasn't designing a perfect coverage strategy - it was simply picking a practical starting point."

First dataset: "a small dataset of ~30 real (sanitized) resolved IT tickets, chosen from our internal IT help desk to cover common request categories like: Access & Identity (e.g. IDP, SSO, Software Access); VPN and connectivity issues; Device / OS support (updates, performance, hardware issues)."

Intentionally simple first checks:
- Deterministic "smoke" checks:
  - "Runtime health: the agent ran with no crashes/timeouts, request succeeds end-to-end."
  - "Output shape: the response matches the expected schema/format (even before judging content)."
  - "State & persistence: thread/session created and the conversation was persisted properly in our application database."
  - "Basic Tool Sanity Check: All necessary tools were correctly invoked with appropriate inputs and completed their execution without errors."
- "LLM-as-judge: We started with an off-the-shelf evaluator from OpenEvals (Correctness) that compares the agent response to the reference output from the same resolved-ticket dataset."

Expansion to nuanced checks: "Once that baseline existed, we expanded with smaller, use-case-specific datasets to probe specific behaviors – including session memory, KB retrieval, grounding and conflict resolution, and guardrails," moving "from one correctness score to a more comprehensive set of checks":
- 'KB grounding / Citations: "Does every factual claim trace back to the provided KB content?" (We verify this using LangSmith's prebuilt hallucination / answer relevance checks).'
- 'Conflict handling: "When policies vary by region/time, did the agent ask for clarification or pick the latest applicable policy?" (or the prebuilt correctness check).'
- 'Guardrails: "Did the agent refuse when required?" / "Did it avoid revealing internal tool names or prompt content?" (or the prebuilt toxicity / conciseness checks).'
- "KB usage timing: The KB should be fetched at a reasonable point (not too early, and not after the answer is already formed) using AgentEvals' Trajectory LLM-as-judge."
- "Guardrail ordering: Safety/policy guardrails should run at the right stage (before producing the final answer). This is another trajectory check."

### Framework: langsmith/vitest
"To implement this layer, we utilized the LangSmith Vitest integration. This approach provides the power of a battle-hardened testing framework (Vitest) while remaining seamlessly integrated with the LangSmith ecosystem."

"With this setup, every CI run is automatically logged as a distinct experiment in the LangSmith platform, and each test suite functions as a dataset. This gives us the visibility to drill down into specific runs and see exactly where the agent diverged from the ground truth, making it easy to verify the impact of any code changes before they reach production."

### Hard lesson and parallelization fix
> "At first, our offline evaluations ran serially. The standard development loop—eval (fail) → fix → re-eval (pass)—became a major bottleneck."

> "We found that a slow feedback loop inevitably compromises either our testing depth or our development pace. To sustain high-velocity shipping without regressions, we realized the evaluation process had to be fast enough to ensure a frictionless iteration loop."

Solution: "By optimizing our Vitest and LangSmith integration, we achieved a massive speed increase by distributing the load across local workers and remote API calls. The key was a hybrid approach: parallelizing test files to maximize CPU usage and running LLM evaluations concurrently to handle I/O-bound latency."

- "Parallelism (CPU-Bound): We leverage Vitest's pool:'forks' to distribute the workload across multiple cores. By assigning each Dataset Shard to a separate test file, we allow multiple worker processes to run in parallel without competing for CPU."
- "Concurrency (I/O-Bound): Within each test file, we use ls.describe.concurrent to maximize throughput. Since LLM evaluations are high-latency, concurrency allows us to overlap the latency by firing off dozens of evaluations at once, ensuring the runner never sits idle."
- "The Eval Function: This is the core logic responsible for evaluating each example. We use it to run a two-tiered validation in a single pass: Deterministic Baseline: Hard assertions to ensure the agent adheres to the response schema and maintains state persistence (via checkpointer/storage). LLM-as-a-Judge: Semantic grading against a 'Golden Dataset'. We leverage open-source libraries like OpenEvals and AgentEvals to score dimensions like correctness and groundedness."
- "The Result: Comprehensive feedback over hundreds of examples in minutes!"

Benchmark setup: "Benchmarking results for 20 sanitized IT tickets using a MacBook Pro 16-inch (Nov 2023, Apple M3 Pro, 36 GB RAM, macOS Tahoe 26.2):"

| Execution Mode | Total Duration | Speedup vs Sequential |
|---|---|---|
| Parallel + Concurrent | 18.60s | 8.7x faster |
| Concurrent Only | 39.30s | 4.1x faster |
| Sequential | 162.35s | Baseline |
