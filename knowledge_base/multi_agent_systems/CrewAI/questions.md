---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: crewAIInc/crewAI
### Q1. What distinguishes CrewAI Crews from CrewAI Flows?
> [!tip]- Answer
> Crews optimize for autonomy and collaborative intelligence with role-based agents that decide, delegate, and specialize on complex tasks. Flows provide precise event-driven control with execution-path management, state handling, Python integration, and conditional branching. The two are complementary and work together in production-grade apps. See [[wiki/01-overview|Overview]].
### Q2. What are the setup prerequisites and scaffold commands for a new JSON-first crew?
> [!tip]- Answer
> Setup requires Python >=3.10 and <3.14, installing `uv` and then the CLI with `uv tool install crewai` (verified via `uv tool list`). A JSON-first crew is scaffolded with `crewai create crew <project_name>`, placing agents in `agents/*.jsonc` and crew settings in `crew.jsonc`. The older Python/YAML scaffold uses the `--classic` flag. See [[wiki/01-overview|Overview]].
### Q3. What does the `Crew` model wire together, and which `Process` modes are allowed?
> [!tip]- Answer
> `Crew` is a Pydantic model wiring `Agent`, `Task`, `Knowledge`, `Memory`, `SecurityConfig`, `Fingerprint`, `CheckpointConfig`, planning, training, RPM control, and the event bus. The `Process` enum allows only `sequential` and `hierarchical` modes. Task execution adds typed events plus guardrails and tool-failure handling. See [[wiki/02-lib|lib]].
### Q4. How are the Flow DSL and the LLM layer structured?
> [!tip]- Answer
> The public `Flow` class is a thin re-export over `crewai.flow.dsl` decorators (`@start`/`@listen`/`@router`, `or_`/`and_`), flow definitions, runtime, and a conversational mixin, with `FlowConfig` holding HITL and input providers. The LLM stack is a provider-dispatching `LLM` facade over an abstract `BaseLLM` that emits call-started/completed/failed and stream/thinking-chunk events. Per-provider completions live under `llms/providers/`. See [[wiki/02-lib|lib]].
### Q5. How is the `docs/` corpus organized across locales and versions?
> [!tip]- Answer
> The live tree is `docs/edge/` with four locales (`en`, `ko`, `pt-BR`, `ar`), holding roughly 31,000 source files that are almost all `.mdx`. Every release from `v1.10.0` to `v1.15.25` is snapshotted under `docs/vX.Y.Z/`. English-first edits go under `docs/edge/en/` and are synced to the other locales. See [[wiki/03-docs|docs]].
### Q6. What is the AMP REST crew lifecycle and its machine-readable contract?
> [!tip]- Answer
> The lifecycle is `GET /inputs` to fetch required inputs, then `POST /kickoff` returning a `kickoff_id`, then `GET /status/{kickoff_id}` to poll execution, all authorized with a Bearer crew token against a per-crew base URL. Each endpoint has a thin `.mdx` stub delegating rendering to an `openapi:` spec reference. The contract is `docs/edge/enterprise-api.base.yaml` (OpenAPI 3.0.3, CrewAI AMP API, BearerAuth). See [[wiki/03-docs|docs]].
### Q7. What contributor rules govern LLM-generated content and first-time PRs?
> [!tip]- Answer
> AI/LLM-authored PRs and issues must carry the `llm-generated` label or face closure without review. First-time contributors must link an existing open issue in the PR, enforced by the PR template and the `ftc-require-issue` workflow that comments, labels `needs-issue`, and closes violators. Issue creation is restricted to the bug-report and feature-request structured forms. See [[wiki/04-github|.github]].
### Q8. How do CI gates and releases work in this repo?
> [!tip]- Answer
> The `linter`, `tests`, `type-checker`, and `vulnerability-scan` workflows share a paths-filter gate so docs-only PRs skip code checks while a summary job keeps branch protection green. They run ruff, sharded pytest, mypy, and pip-audit with a pinned ignore list. Releases ship via manual `publish.yml` to PyPI plus a scheduled `nightly.yml` canary stamping dev versions across packages. See [[wiki/04-github|.github]].
### Q9. What do the standalone `scripts/` do, and what convention do they share?
> [!tip]- Answer
> The scripts are manual runners outside the shipped library: a PDF-input inspector/kickoff debugger, Edge and historical docs-freeze tools, a docs.json version-prefix migration, and a three-agent Firecrawl-backed Flow tracing demo. All resolve the repo checkout as their root and prefer local `lib/*/src` paths or `.env` over installed packages. Most need no LLM except kickoff/tracing modes. See [[wiki/05-scripts|scripts]].
### Q10. What conventions do the top-level files set for the monorepo?
> [!tip]- Answer
> `.editorconfig` enforces UTF-8, LF endings, and 2-space Python indents, while `.env.test` supplies fake CI credentials with telemetry disabled and a warning to leave `CREWAI_PLATFORM_INTEGRATION_TOKEN` unset. `.pre-commit-config.yaml` runs ruff, ruff-format, and mypy hooks, and `AGENTS.md` plus `DOCS_TRANSLATIONS.md` require English-first MDX edits synced to `ar`/`ko`/`pt-BR`. `conftest.py` bootstraps pytest with env loading, VCR patches, and state-isolating fixtures. See [[wiki/06-top-level-files|top-level-files]].
### Q11. Would you recommend building a regulated approval workflow with auditable deterministic steps as Flows orchestrating Crews, and why?
> [!tip]- Answer
> Yes, that structure fits best because Flows give deterministic execution paths, state management, conditional branching, and checkpointing needed for auditability. Crews inside Flow steps supply autonomy only where judgment or collaboration is needed, keeping the rest strictly controlled. A pure-Crew design would trade away the determinism an approval workflow requires. See [[wiki/01-overview|Overview]].
