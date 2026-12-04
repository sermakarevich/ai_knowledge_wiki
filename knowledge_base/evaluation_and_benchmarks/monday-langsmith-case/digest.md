> [[index|Wiki]] | [[summary|Summary]]
# monday Service + LangSmith: Building a Code-First Evaluation Strategy from Day 1 — Digest

## 1. [[wiki/01-code-first-evaluation-strategy-from-day-1|Code-First Evaluation Strategy from Day 1 (monday Service + LangSmith)]]
**In one sentence:** monday Service made evaluation a Day 0 requirement for its LangGraph-based ReAct service agents, building a dual-layer offline ("safety net") plus online ("monitor") framework with evals as version-controlled code that cut feedback loops 8.7x (162s to 18s).
- monday Service is an AI-native Enterprise Service Management platform whose AI service workforce is a customizable, LangGraph-based ReAct agent that resolves inquiries using customers' own KB articles and tools.
- The team treated evaluation as a "Day 0 requirement" rather than a last-mile check, embedding evals into development before Alpha users found gaps.
- ReAct autonomy creates cascade risk: each reasoning step depends on the last, so a minor prompt or tool-call deviation can cascade into a significantly different and potentially incorrect outcome.
- The strategy has two pillars: Offline Evaluations ("The Safety Net") as unit-test-like golden-dataset checks, and Online Evaluations ("The Monitor") for continuous end-to-end business quality (e.g. Automated Resolution and Containment rates).
- The first offline suite used ~30 real sanitized resolved IT tickets (Access & Identity, VPN/connectivity, Device/OS support) with deterministic smoke checks plus off-the-shelf OpenEvals Correctness LLM-as-judge.
- Offline checks expanded from one correctness score to KB grounding/citations, conflict handling, guardrails, KB usage timing, and guardrail ordering, using LangSmith prebuilt checks, OpenEvals, and AgentEvals trajectory judges.
- The offline layer runs on the LangSmith Vitest integration, where every CI run logs as a distinct LangSmith experiment and each test suite functions as a dataset.
- Parallelizing with Vitest `pool:'forks'` (CPU-bound, one dataset shard per test file) plus `ls.describe.concurrent` (I/O-bound LLM latency overlap) cut 20-ticket runs from 162.35s sequential to 18.60s (8.7x faster).

## 2. [[wiki/02-online-evaluations-the-monitor|Pillar B: Online Evaluations — "The Monitor"]]
**In one sentence:** monday Service complements static offline evals with LangSmith online multi-turn evaluators that score whole production conversation trajectories in real time, while managing the judges as version-controlled TypeScript code deployed via a CI/CD reconciliation loop.
- Offline evals are static snapshots of synthetic or sanitized examples, so monday added Online Evaluations running on real production traces in real time to capture production unpredictability.
- Because their agent handles complex multi-turn dialogues, success is defined by the entire conversation trajectory toward resolution, not by any single response.
- LangSmith's Multi-Turn Evaluator uses LLM-as-a-judge with custom prompts to grade the whole thread, measuring high-level outcomes like user satisfaction, tone, and goal resolution.
- The multi-turn setup went live quickly: a custom inactivity window marks when a session is "complete" and ready for evaluation, and a sampling rate balances data volume against LLM costs.
- Judges moved into the repo as structured TypeScript objects (Evaluations as Code), e.g. a `MultiSignalEvaluationPrompt` named `conversation-analysis` on `gpt-5.2-pro` with high reasoning effort, so they get version control, peer review, and CI/CD like production code.
- Code-based judges unlocked AI-IDE prompt refinement (Cursor, Claude Code) and offline evaluations of the judges themselves before they touch production traffic, aided by LangChain's Documentation MCP, LangSmith MCP, and LangChain Chat.
- A custom `yarn eval deploy` CLI in CI/CD keeps the repo as Source of Truth via a three-step Reconciliation Loop: Sync Prompts, Reconcile Rules, Prune zombie evaluations/prompts.

## The argument in five moves
1. monday Service ships a LangGraph-based ReAct service agent whose step-on-step autonomy makes small prompt or tool-call deviations cascade, so evaluation must be a Day 0 requirement rather than a last-mile check.
2. The response is a dual-layer framework: offline evaluations as a unit-test-like safety net on golden datasets plus online evaluations as a continuous monitor of end-to-end business quality.
3. Offline starts deliberately small — ~30 sanitized IT tickets with deterministic smoke checks plus one OpenEvals correctness judge — then expands to grounding, conflict handling, guardrails, timing, and trajectory checks.
4. Offline is made fast enough to sustain velocity by running on the LangSmith Vitest integration with hybrid parallelism and concurrency, cutting 20-ticket runs from 162.35s to 18.60s.
5. Online covers what static snapshots cannot by grading whole multi-turn production threads in real time for satisfaction, tone, and resolution, with completion windows and sampling to control cost.
6. All judges are managed as version-controlled TypeScript Evaluations as Code, refined in AI IDEs and pre-tested offline, and deployed through a `yarn eval deploy` reconciliation loop that syncs, reconciles, and prunes, pointing toward Evaluations as Infrastructure.
