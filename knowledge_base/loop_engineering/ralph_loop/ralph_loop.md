# The Ralph Loop

Part of [[../loop_engineering|loop_engineering]] — The Ralph lineage: originating spec, manifesto, history, first-principles walkthroughs, canonical repos and implementations.

## Papers

- [[AwesomeRalph/summary]] — Curated awesome-list of Ralph resources: official essays, the "3 phases, 2 prompts, 1 loop" playbook, 15 implementations across tools, and community threads. (repo)
- [[BriefHistoryOfRalph/summary]] — Chronology of the Ralph technique (Jun 2025–Jan 2026): fresh isolated context per iteration and spec quality are the real bottlenecks, not loop mechanics. (HumanLayer)
- [[EverythingIsARalphLoop/summary]] — Huntley's manifesto that the self-improving loop is the primitive unit of software; monolith over multi-agent, engineer away each failure domain permanently.
- [[HowToRalphWiggum/summary]] — Canonical Ralph reference repo: while-loop + PROMPT.md, IMPLEMENTATION_PLAN.md as persistent shared state, separate plan/build prompts, parallel-read subagents. (repo)
- [[InventingTheRalphWiggumLoop/summary]] — Huntley on inventing Ralph: context window as a managed sliding array, one task per loop to avoid context rot/compaction; ~$10/hr commoditizes software development. (Dev Interrupted podcast)
- [[RalphLoopAgent/summary]] — Vercel's ~400-LOC AI SDK wrapper: a while-true outer loop around `generateText` until a `verifyCompletion` predicate passes; composable iteration/token/cost stop conditions. (repo)
- [[RalphLoopPlugin/summary]] — Anthropic's official Claude Code `ralph-loop` plugin: a Stop hook blocks session exit and re-injects the prompt until a completion promise or max-iterations fires. (repo)
- [[RalphWiggumLoopFromFirstPrinciples/summary]] — Live first-principles walkthrough of the Ralph loop: spec-first workflow, context-window-as-array, the `specs/README` PIN lookup table, and the Loom platform. (video)
- [[RalphWiggumSoftwareEngineer/summary]] — The originating Ralph spec: run a coding agent in a bash while-loop, one task per iteration, correctness from test/build backpressure; $50k contract delivered for $297. (Geoffrey Huntley)
