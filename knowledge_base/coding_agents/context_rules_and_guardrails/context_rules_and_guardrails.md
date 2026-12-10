# Context Rules and Guardrails

Part of [[../coding_agents|coding_agents]] — Steering the agent: repo context files, shared guidelines, architectural guardrails, and giving agents room to work.

## Papers

- [[CursorRules/summary]] — Cursor Rules are persistent briefings compensating for stateless LLMs: project, user, team, and AGENTS.md types scoped via frontmatter globs.
- [[BuildingSharedCodingGuidelinesForAiAndPeopleToo/summary]] — Explicit shared coding rules with right-and-wrong examples, because fast AI helpers lack team context; living guidelines keep human and AI code consistent.
- [[GuardrailsInPractice/summary]] — AI-written Java varies by tool and is hard to review; write shared rules once in AGENTS.md and enforce them automatically from laptop to CI to runtime.
- [[EvaluatingAgentsMdAreRepositoryLevelContextFilesHelpfulForCodingAgents/summary]] — LLM-generated AGENTS.md/CLAUDE.md reduce coding agent success and raise cost 20%+; human-written help only ~4%.
- [[ClaudeMdJavaProjectMasteryTeachingClaudeCodeYourCodebase/summary]] — A short CLAUDE.md at the project root tells AI helpers tools, build commands, layout and rules so Java code fits the project from the start.
- [[AcceleratingJavaSpringBootAiCodingAgents/summary]] — Organize Spring Boot repos so AI agents follow shared rules, pass automatic checks, test against safe database copies, and never touch real secrets.
- [[ArchUnitAsAGuardrailForAiGeneratedCode/summary]] — ArchUnit tests enforce architectural boundaries on AI-written code, failing builds on violations; a hidden CI suite prevents evasion and catches drift early.
- [[CodingAgentsAreEffectiveLongContextProcessors/summary]] — Off-the-shelf coding agents beat dedicated long-context systems by 17.3% by treating corpora as filesystems.
- [[BridgingCodePropertyGraphsAndLanguageModelsForProgramAnalysis/summary]] — codebadger MCP server bridges Joern's CPG engine with LLMs; discovered a new buffer overflow in libtiff.
- [[GiveYourAgentALaboratory/summary]] — Give coding agents their own laboratory with benchmarks, screenshots, and verification tools so they self-correct instead of asking humans to check work.

- [[SpotifyPortal/summary]] — Offloads bulk reading and routine writing to cheap worker models via portal modes, cutting frontier-model tokens ~90% on a Java monorepo.
