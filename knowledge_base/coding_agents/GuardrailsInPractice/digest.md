> [[index|Wiki]] | [[summary|Summary]]
# Guardrails in Practice — Digest
## 1. [[wiki/01-keeping-ai-assisted-java-code-consistent-safe-and-shippable|Keeping AI-assisted Java code consistent, safe, and shippable]]
**In one sentence:** Define standards once in AGENTS.md, let Checkstyle / SpotBugs / ArchUnit plus Makefile, Git hooks, CI and Kubernetes runtime guardrails enforce them automatically, and loop agents through generate → verify → fix → re-verify so AI-assisted Java stays consistent, safe, and shippable.
## Key points
- AI agents are powerful but unpredictable: different agents/versions write differently, each tool has its own idea of good code, small prompt changes alter output, with no accountability for style, bugs, or architecture.
- Guardrails work in two complementary layers — Context tells the agent the rules up front via AGENTS.md, Enforcement catches what slips through via static analysis, hooks, CI, and runtime.
- AGENTS.md is the agent-agnostic plain-Markdown single source of truth at the workspace root, merged top-down with nearest-wins overrides for module- and directory-specific rules.
- The Java enforcement trio runs in one command (`mvn verify` or `make coverage`): Checkstyle for style/naming/formatting, SpotBugs for bytecode bug patterns, ArchUnit for layering/cycles/forbidden APIs — if any gate fails the build stops, no green build → no merge.
- ArchUnit is pure static analysis on compiled `.class` files with no Spring context or running app, using a `what().that(predicate).should(condition)` DSL and reporting failures with FQN + line + reason.
- The agent feedback loop is generate → `mvn verify` (Checkstyle · SpotBugs · ArchUnit · tests) → violations fed back with report + AGENTS.md for fixes → re-run until green, then human functional review.
- Defense in depth shifts left and extends to runtime: Makefile + version-controlled `.githooks/` + pre-push `verify`, blocking CI, then Kubernetes probes, resource limits, manifest validation and admission policies, debugged via events/logs/exec/debug and tightened with Telepresence/mirrord.
## 2. [[wiki/02-thank-you|Thank you 🙏]]
**In one sentence:** Try the guardrails on one repo this week by adding AGENTS.md, build checks, and git hooks, then bring questions to discussion.
## Key points
- The chunk proposes a one-repo, one-week trial rather than a wider rollout.
- Step one of the trial is to drop an `AGENTS.md` file at the repository root.
- Step two is to add Checkstyle to `mvn verify`.
- Step three is to add SpotBugs to `mvn verify`.
- Step four is to add one ArchUnit rule to `mvn verify`.
- Step five is to wire `.githooks/` through the project's Makefile.
- Questions and discussion are explicitly welcomed as the closing invitation.
- The slide lists references: agents.md, ArchUnit docs, and the project's Makefile and `.githooks/`.
## The argument in five moves
1. AI-assisted Java is powerful but unpredictable, so standards must be defined once in AGENTS.md rather than left to each agent, tool, or prompt.
2. Context up front plus automatic enforcement behind it makes the right thing easy and the wrong thing fail loudly on every run.
3. Checkstyle, SpotBugs, and ArchUnit turn style, bug patterns, and architecture into one blocking `mvn verify` gate where no green build means no merge.
4. The agent loop of generate → verify → fix → re-verify, shifted left through Makefile and Git hooks and extended to Kubernetes runtime guardrails, keeps feedback fast and cheap.
5. Each layer catches what the previous one missed, so start small — try it on one repo this week — and let the machines hold the standard while agents and humans move faster.
