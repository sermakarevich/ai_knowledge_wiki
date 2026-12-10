# Loop Engineering

Engineering the **agentic control loop** itself — the discipline named by the mid-2026 shift "stop prompting coding agents; design the loops that prompt them." Covers loop architecture (triggers, verifiable goals, stop/exit conditions), loop safety (sandboxed YOLO mode, scoped credentials, verification gates), self-correction as loop design, fleet-scale operation, and the **Ralph loop** lineage (running an agent in a bash `while` loop, one task per iteration, correctness via test/build backpressure).

Distinct from `agent_harness` (the scaffolding *around* a single run) and from "looped transformers" (an architecture). Here the **loop** is the unit of work.

A curated master list of external resources (articles, videos, repos) lives in [[RESOURCES]].

## Subtopics
- [[fleet_multi_agent_scale/fleet_multi_agent_scale]] — Running loops in production: fleet runtimes, orchestration landscapes, event-driven and hill-climbing loops at scale. (4 papers)
- [[loop_foundations/loop_foundations]] — What loop engineering is: explainers, playbooks, practitioner walkthroughs, and the evidence that feedback beats prompts. (7 papers)
- [[memory_state_continuity/memory_state_continuity]] — What persists between iterations: loop memory, cross-session verification, context updating, and evolving repo state. (4 papers)
- [[ralph_loop/ralph_loop]] — The Ralph lineage: originating spec, manifesto, history, first-principles walkthroughs, canonical repos and implementations. (9 papers)
- [[self_refinement_patterns/self_refinement_patterns]] — The 2023 academic lineage of self-correcting loops: thought+act, verbal reinforcement, generate-feedback-refine, and compiler-verified descendants. (4 papers)
- [[verification_safety_gates/verification_safety_gates]] — Knowing when to stop: sandboxed execution, independent verifiers, risk gates, and the compiler as a correctness gate. (4 papers)

</content>
- [2026-10-31 loop engineering article](../../media/2026-10-31-loop-engineering/index.md) — kinds, origins, benefits with evidence, promoters and bias, how to build a loop that stops; own experiment with five loop designs on ten tasks.
