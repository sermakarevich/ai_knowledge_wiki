> [[index|Wiki]] | [[summary|Summary]]
# Building shared coding guidelines for AI (and people too) - Stack Overflow — Digest

## 1. [[wiki/01-ground-rules|Ground rules]]
**In one sentence:** Coding agents need explicit, demonstrative shared guidelines because they lack human tacit context, so teams must ground agent output in the existing stack and conventions and inject determinism through clear documentation, examples, and error feedback.
## Key points
- In 2026 engineers write less code by hand and use coding agents that write from designs, so agent output must follow enterprise standards via generator-supported guidelines files.
- Agents differ from junior hires because they are fast but lack codebase context and tacit pattern learning (“smells”/vibes), shifting human burden to design, architecture, and code review as first look at code.
- Agent code must interoperate with production code by using the same languages and libraries and hooking into existing build, deployment, and platform systems — e.g., if the front end uses Express, the agent should not code with React.
- Team methodologies cannot be assumed common knowledge with agents, including universal best practices, team culture, and intentional deviations such as DRY and separation of configuration from code.
- Guideline decisions must cover naming, tabs vs. spaces, layout, exceptions/logging, and comments, because small arbitrary choices have downstream review and comprehension impacts.
- Guidelines must be clear, consistent, non-idiomatic, and explicit with objective reasons and edge cases covered, tested by bad-faith misinterpretation because AI loves predictable patterns.
- Teams must provide correct vs. incorrect examples plus a “gold standard” file, and treat errors and human dialogue as feedback to iteratively update `agents.md` while retaining linters, formatters, and static analysis.

## The argument in five moves
1. Engineers now design while coding agents write, so agent output must conform to enterprise standards via supported guidelines files.
2. Agents cannot be onboarded like junior hires because they lack tacit codebase context, which shifts human work to design, architecture, and review.
3. The first ground rule is interoperability: agent code must reuse the existing languages, libraries, builds, and platform systems rather than freelancing a new stack.
4. The second ground rule is explicitness: nothing about methodology or small style decisions can be assumed, so guidelines must state them plainly with reasons and edge cases.
5. Good documentation works for both people and agents when it is predictable, example-driven with correct/incorrect and gold-standard patterns, and iteratively refined from errors and team dialogue while keeping deterministic linters and formatters.
