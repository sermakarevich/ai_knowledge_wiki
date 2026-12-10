# DIY Guides and Courses

Part of [[../agent_harness|agent_harness]] — Learn by building: practical guides, courses, handbooks, and pattern collections for harness builders.

## Papers

- [[APracticalGuideToBuildingAgents/summary]] — OpenAI's practical guide covering agent definition, tool taxonomy (data/action/orchestration), single-vs-multi-agent orchestration patterns, and layered guardrails; start simple, add complexity only when needed.
- [[BuildYourOwnAgentHarness/summary]] — iii framework decomposes the harness into ~13 independent WebSocket workers on a shared bus, each exposing capabilities via one `iii.trigger()` primitive; any layer is independently swappable.
- [[HowToBuildACustomAgentHarness/summary]] — Agent = model + harness; LangChain create_agent minimal loop plus composable middleware delivers right context each step for task-harness fit.
- [[LangChainCustomHarness/summary]] — Minimal create_agent harness plus composable middleware; production stacks pick capability groups by lifespan.
- [[HarnessEngineeringCourse/summary]] — 15-chapter teaching codebase adding one harness primitive per chapter; model asks, harness decides.
- [[LearnHarnessEngineering/summary]] — Course teaching reliable coding agents via environment design, state, verification, and control; harness as closed-loop system, not smarter model.
- [[HarnessHandbook/summary]] — Auto-generated handbook organized by function, not files, makes evolving harnesses navigable and editable.
- [[BuildingEffectiveAICodingAgents/summary]] — OPENDEV: open-source terminal coding agent with 5-layer safety, adaptive context compaction, multi-model routing.
- [[NOOAObjectOrientedAgents/summary]] — Represents an LLM agent as a plain Python object -- methods are actions, fields are state, docstrings are prompts -- combining six model-facing capabilities no other of 14 surveyed frameworks unify; 82.2% SWE-bench Verified.
- [[NaturalLanguageHarnesses/summary]] — Harness as portable natural-language doc run by a shared runtime; matches coded harnesses on benchmarks.
- [[AGENTIC_ENGINEERING_PATTERS/summary]] — Practitioner guide: harness quality, review discipline, and reusable knowledge as the engineer's new core responsibilities.

- [[OpenAIHarnessEngineering/summary]] — Ships a real product with zero hand-written code over five months via coding agents, formalizing harness engineering around repo maps, legibility, enforced architecture, and agent review.
- [[SydneyRunkle20260918/summary]] — Archived social post whose record preserves no readable text beyond its link, timestamp, and engagement counts, so no substantive claim can be summarized.
