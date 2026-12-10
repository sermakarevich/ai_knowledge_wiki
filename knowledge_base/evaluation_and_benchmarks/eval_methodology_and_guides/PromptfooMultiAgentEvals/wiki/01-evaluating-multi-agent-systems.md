> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluating Multi-Agent Systems: Scope, Tooling and Success Criteria

**In one sentence:** Judging a multi-agent app means grading whole "agentic episodes" (decisions, tool calls, evidence, outcome) at three scopes (agent, handoff, workflow) against a written success contract, using Promptfoo as runner and Codex as helper, shown on a five-agent Mars Mission Control example.

## Key points
- The core question is "did the system do the job?", and the final response alone cannot answer it: a coordinator may follow a specialist's wrong advice, a specialist may reason well from incomplete evidence, and capable agents may together repeat work, miss a handoff, or declare success too early.
- The evaluation unit is an agentic episode: a task unfolding through decisions, tool calls, returned evidence and a final answer or state change. Graders check whether the agent retrieved the right evidence, respected authority and budget, made supported decisions and reached the required outcome.
- Promptfoo (open source, part of OpenAI after the March 2026 acquisition) provides test cases, assertions, recorded outputs and scores, and a web viewer; Codex helps inspect the app, build recording/replay code and investigate failures. The engineering team still defines success and correctness evidence.
- The running example is a five-agent Mars Mission Control simulation built with the OpenAI Agents API: Mission Director, Life Support, Power & Thermal, Weather & Navigation, Risk Review. Each role needs its own cases and grading criteria.
- Evidence is connected under constraints (for example a crew return depends on mobility, communications, power and a hazard deadline), so the eval must check retrieval, calculations, handoffs and authority boundaries, not only the recommendation.
- Step 1: map one representative task end to end and write success criteria at two levels (per-agent contribution and whole-system outcome), plus constraints (permissions, deadlines, tool budgets, required evidence) and at least one plausible response that should fail. The product owner reviews the contract before it becomes a grader.
- Step 2: use three test scopes (individual agent, handoff, complete workflow). Competing configurations get the same input, e.g. a frozen set of specialist reports for the coordinator, and passing component tests do not prove the workflow works.
- In the replay, consultation tools returned recorded reports, not fresh specialist runs, which limits what the component test shows. Model-selection comparisons were single-agent; a separate end-to-end follow-up exercised the final team on new simulated conditions.

---

## Why final-response checks are not enough
A useful evaluation makes failures visible and helps decide what to change: a model or reasoning setting, a tool, an instruction, or the application's definition of completion. One test can exercise several dependent steps, and a simple assertion can catch a consequential failure inside that multi-step behaviour.

Figure 1 (described): start with realistic examples and reviewed expectations. Pilot and comparison results can expose application defects; diagnose them, harden the app, add regression tests, then validate again. Keep model choices provisional until the assembled workflow meets its requirements.

## Where Codex and Promptfoo fit
- Promptfoo: define test cases, choose models or application endpoints, specify assertions; it runs tests, records outputs and scores, and offers a web viewer for side-by-side comparison. Its CLI and library fit into a development workflow.
- It compares configurations on the same cases and exposes the outputs and grades behind each result.
- The article focuses on evaluation: a custom adapter exercises tool-using agents, grades their episodes and lets you inspect results.
- Codex: inspects the application, builds recording and replay code, investigates failures.

## The running example: Mars Mission Control
| Agent | Role |
|---|---|
| Mission Director | Selects specialists, combines evidence, proposes a response for human authorization |
| Life Support | Cabin conditions and air processing |
| Power & Thermal | Electrical reserves and cooling |
| Weather & Navigation | Hazards, navigation, crew location |
| Risk Review | Challenges assumptions, finds evidence gaps, flags unsafe trade-offs |

- Evidence types: timestamped telemetry and recent readings; safety protocols (permitted actions, durations, prerequisites); measured objectives and command execution results; simulated orbital, maintenance and crew reports. These reports cross-check the same simulator observations and are not independent sensor measurements.
- Specialists can use an arithmetic tool to check numerical forecasts; the Director combines their reports into a proposed plan for human review.
- "A calculation can be numerically correct but rely on the wrong assumptions or omit a prerequisite." Similar dependencies appear in business agents combining customer records, policy documents, inventory and tool results.

## 1. Map the workflow and define success
- Start with one representative task; follow it from request through coordinator, specialists, tools and outcome. For each agent record responsibility, inputs, tools, expected output and the consumer of that output.
- Evaluation scope is shown by numbered boundaries; the outer boundary covers all components and branches (authorization, execution, verification, failure handling). Smaller tests isolate an agent's episode or a handoff; the coordinator can be tested as an individual agent. Use controlled approve/decline inputs to test authorization behaviour across separate cases.
- Two levels of success can differ: a research agent returns supported claims and citations, while the system must resolve conflicting evidence; a support specialist identifies the right action, while the system must execute the authorized action and verify completion.
- Include at least one plausible response that should fail; it "often exposes ambiguity more quickly than another example of a good answer."
- Ask Codex to inspect real entry points and tool implementations before proposing tests, and check documentation against the execution path.
- First deliverable: a workflow map and a written success contract, reviewed by the person responsible for product behaviour.

## 2. Evaluate agents, handoffs, and the complete workflow
| Scope | What you exercise | What it helps diagnose |
|---|---|---|
| Individual agent | One role, controlled input, permitted tools | Reasoning, retrieval, calculations, role compliance |
| Handoff | A producer's output as the next agent's input | Missing information, incompatible structure, lost uncertainty, conflicting advice |
| Complete workflow | The actual agents working together from a user request | Routing, coordination, recovery, resource use, final outcome |

Figure 2: component tests help locate defects; workflow tests establish whether the parts work together.

- An individual-agent test can still have several steps (retrieve a record, call a calculator, respond); treat it as one episode and keep tool activity with the answer.
- For fair role comparison, give competing configurations the same starting input; include imperfect or contradictory reports when handling them is part of the coordinator's job.
- Replayed handoffs isolate a component; newly generated handoffs expose interactions.
- In Promptfoo, give each role its own review view plus a consolidated overview, and keep phase labels when tools or the grading contract changed. Five role views each hold nine cases; the overview is an index of staged experiments, not a combined-team test, and aggregate pass rates are hidden because configurations cover different roles and phases.

**Covers:** Introduction through "2. Evaluate agents, handoffs, and the complete workflow" (author byline, Codex and Promptfoo, Mars Mission Control example, steps 1 and 2).
