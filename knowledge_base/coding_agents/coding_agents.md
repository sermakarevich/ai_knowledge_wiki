# Coding Agents & Code Generation

Research on **LLM-powered coding agents, code generation, program analysis, software engineering workflows**, and spec-driven development.

## Subtopics
- [[agent_harnesses_and_tooling/agent_harnesses_and_tooling]] — The tools themselves: terminal agents, IDE harnesses, model routers, and how the flagship coding products work. (9 papers)
- [[code_review_and_quality_gates/code_review_and_quality_gates]] — Keeping AI-written code honest: agentic reviewers, review workflow redesign, shipping discipline, and judging output. (10 papers)
- [[context_rules_and_guardrails/context_rules_and_guardrails]] — Steering the agent: repo context files, shared guidelines, architectural guardrails, and giving agents room to work. (11 papers)
- [[empirical_productivity_security_cost/empirical_productivity_security_cost]] — Measured reality: productivity studies, Copilot field data, security weaknesses of generated code, robustness, and what agents cost. (17 papers)
- [[parallel_multi_agent_orchestration/parallel_multi_agent_orchestration]] — Many agents, one codebase: fleet control planes, parallel development, worktrees, and long-running autonomous coding. (9 papers)
- [[practitioner_workflows_field_reports/practitioner_workflows_field_reports]] — How practitioners actually work: personal setups, solo-founder loops, months-long field reports, and keeping control. (16 papers)
- [[spec_driven_development/spec_driven_development]] — Specs as the source of truth: contract-first development, executable architecture, doc-driven loops, and multi-repo orchestration. (15 papers)
- [[testing_debugging_and_repair/testing_debugging_and_repair]] — Finding and fixing: program repair, debugging agents, test governance, refactoring, and verification before merge. (13 papers)

## Research

- [[../../media/2026-10-31-agent-harnesses/article|Agent harnesses: what forty products do between the prompt and the model]] — 44 coding-agent harnesses (vendor CLIs, open terminal agents, editor agents, cloud agents, SDKs, research harnesses) compared on loop, first request, edit tool, subagents, structured output, permissions, hooks and cost; four measured on one ticket, Terminal-Bench read with the model fixed, 44 product bullets and a decision guide.
- [[../../media/2026-10-29-ai-code-review/article|AI code review, part 1: theory]] — What a code review was for (four jobs; defects 14 percent of comments), what the diff does not carry, review practice by team, the same model as coder and reviewer, review calls at every step, tracing a finding to its cause, and why no published metric says whether a reviewer is right. Part 2 is the product survey below.
- [[../../media/2026-10-30-ai-code-reviewers/article|AI code review, part 2: the products]] — 63 reviewer products in seven families compared on what they read (context ladder, fourteen read AGENTS.md, rules from base versus head branch), how they decide (six pipeline shapes, effort levels), what they may do (seven authority steps, thirteen can approve, only Copilot's counts), whether they learn, and how they bill (eight meters, seat-to-usage shift in 2026, the example team at 300 and 600 PRs); one measured PR under four configurations; thirteen head-to-heads; fifteen in-house systems and their cost per review.
- [[../../media/2026-10-31-tdd-agentic-development/article|TDD with coding agents: should the agent write the failing test first]] — Four forms of tests-first (human-written tests given to the agent, the agent writing its own failing test, reproducer-first bug fixes, a loop that stops on green) against the papers, the SWE-bench audits, vendor guidance and one ten-task experiment on Haiku (instruction obeyed 10 of 10, outcome and mutation score unchanged, cost up 17 to 58 percent); 80.2 percent of agent test patches in the wild check almost nothing; mutation testing as the check; the Stop hook against the skill; ten approaches and a decision guide.
- [[research/ai_coding_best_practices/index|ai_coding_best_practices]] — Evidence-backed best practices for using AI coding assistants for writing, debugging, and refactoring code.
- [[ClaudeCodeOverview/summary]] — Terminal-native AI teammate that reads codebases, makes multi-file edits, verifies work, and automates chores via CLAUDE.md, MCP, and scheduled agents.

## Tutorials

- [[tutorials/herdr/index|herdr]] — Herdr, a mouse-first terminal multiplexer for coding agents: install, the workspace→tab→pane→agent model, pane split/move/resize/zoom/swap/close (mouse + `Ctrl+B` + CLI), the full keymap cheat-sheet, and power features (sessions, agents, remote/phone, notifications, plugins).

## Articles
- [[../../media/2026-12-09-sdd/index|Spec-first, code-second: the whole system regenerable from spec]] — Whole-system spec-as-source in five levels with the Marri banking constitution as the running example, tools table, decision guide, and 12 takeaways.
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
