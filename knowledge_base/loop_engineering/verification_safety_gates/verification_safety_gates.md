# Verification and Safety Gates

Part of [[../loop_engineering|loop_engineering]] — Knowing when to stop: sandboxed execution, independent verifiers, risk gates, and the compiler as a correctness gate.

## Papers

-DesigningAgenticLoops/summary]] — Designing safe agentic loops: sandboxed YOLO mode, tightly-scoped credentials, AGENTS.md over MCP, and picking tasks with objective success signals (tests pass). (Simon Willison)
-AgentLoopsCompleteGuide/summary]] — Loop primitives across Claude Code + Codex (`/loop`, `/goal`, `/schedule`); five-part loop anatomy; the worker never grades itself -- always use an independent verifier. (video)
-LoopEngineeringRepo/summary]] — Vendor-agnostic loop-engineering scaffold: seven loop patterns plus CLI tools (`loop-init`/`loop-audit`/`loop-cost`); `patterns/registry.yaml` defines cadence, risk, gates, cost. (Cobus Greyling, repo)

- [[AgenticAutoScheduling/summary]] — Pairs an off-the-shelf LLM proposing loop transformations with compiler legality and timing feedback, achieving 2.66x speedup single-run and 3.54x best-of-five.
