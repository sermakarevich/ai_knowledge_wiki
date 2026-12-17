# Agent Harness & Engineering

Research on the **harness** — the deterministic scaffolding around an LLM that handles tool routing, context management, permissions, and execution. Central thesis of this category: agent quality is mostly a harness problem, not a model problem.

## Subtopics
- [[company_and_framework_harnesses/company_and_framework_harnesses]] — Harnesses in the wild: vendor platforms, company systems, domain-specific harnesses, and auto-generated multi-agent scaffolds. (22 papers)
- [[context_management_and_tool_efficiency/context_management_and_tool_efficiency]] — The context bottleneck and tool-use foundations: editable memory, attention for tools, and why scaffolding matters. (9 papers)
- [[diy_guides_and_courses/diy_guides_and_courses]] — Learn by building: practical guides, courses, handbooks, and pattern collections for harness builders. (13 papers)
- [[harness_theory_and_taxonomy/harness_theory_and_taxonomy]] — What a harness is: layer models, taxonomies, failure modes, scaling laws, and the bitter lessons of scaffolding. (21 papers)
- [[sandboxing_execution_and_local_runtime/sandboxing_execution_and_local_runtime]] — Where agents run: sandboxes, live-forking containers, local runtimes, and infrastructure for long-horizon work. (10 papers)
- [[self_improving_and_meta_harnesses/self_improving_and_meta_harnesses]] — Harnesses that build and improve harnesses: meta-loops, auto-synthesis, and test-time harness adaptation. (12 papers)
- [[voice_and_realtime_agents/voice_and_realtime_agents]] — Harnesses for the real-time world: voice and live media agent pipelines. (6 papers)

## Research

- [[../../media/2026-10-31-agent-harnesses/article|Agent harnesses: what forty products do between the prompt and the model]] — 44 coding-agent harnesses in six families compared on the loop and first request, edit tool, context and memory, subagents, structured output and headless use, permissions and hooks, cost and observability; one failing test measured under Claude Code, OpenCode, Hermes and pi (first request 1,641 to 23,539 tokens, delegation 1.9x and 5.5x), Terminal-Bench with the model held fixed (18.4 points between harnesses), 44 product bullets and a decision guide.

## Tutorials

- [[tutorials/beads/index|beads]] — Beads from zero: a lightweight, dependency-aware issue tracker (embedded Dolt SQL database) for AI coding agents, CLI-first with `--json` for scripting, plus fleet integration.
- [[tutorials/mcp/index|mcp]] — Model Context Protocol (MCP): a weather server and a client.

## Articles
- [[../../media/2026-12-04-dec-priority-papers/index|December 2026 priority papers (2026-12-04)]] — 21 papers on self-improving memory, agentic RAG, lighter harnesses and cheaper training, each with its distilled wiki summary.
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
