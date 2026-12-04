---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: pydantic/pydantic-ai
### Q1. What is Pydantic AI's positioning claim and where does the same agent run?
> [!tip]- Answer
> Pydantic AI is the typed Python AI SDK: an extensible agent loop with every model a string swap away, spanning simple typed data extraction to long-running multi-agent collaboration. The same agent runs behind a web frontend, in the terminal, on a voice call, on a durable background queue, in GitHub Actions, or as a plain object via `run()`. Image generation and embeddings ship in the box while Pydantic Graph and Pydantic Evals are separate packages. See [[wiki/01-overview|Overview]].
### Q2. What is `pydantic-ai-slim` and how is its public surface organized?
> [!tip]- Answer
> `pydantic-ai-slim` is the core agent framework package with minimal required dependencies, requiring Python `>=3.11` and shipping only the `pydantic_ai` wheel. Its entry point re-exports `Agent`, `RunContext`, `Tool`, deferred-approval types, output types, toolsets, models, embeddings, and image generation. Execution rests on `agent/abstract.py` plus run/result/context modules, tools split across `tools.py` and `toolsets/`, reusable behavior via `capabilities/`, and layered model/provider/profile access. See [[wiki/02-pydantic-ai-slim|pydantic_ai_slim]].
### Q3. How are graphs declared and executed in `pydantic_graph`?
> [!tip]- Answer
> `pydantic_graph` is a standalone type-hint-driven graph and finite-state-machine library with no dependency on `pydantic-ai`. Edges are declared via node return-type hints read at runtime, with `BaseNode.run(ctx)` returning the next node or `End[data]`. Graphs are built with `GraphBuilder` from typed steps, decisions, joins with reducers, and fork topology nodes, then run via `Graph.run`/`run_sync`/`iter` stepped through `GraphRun`. See [[wiki/03-pydantic-graph|pydantic_graph]].
### Q4. How does `pydantic_evals` structure offline and online evaluation?
> [!tip]- Answer
> Offline evaluation runs a task function over a `Dataset` of `Case` objects carrying `name`, `inputs`, `metadata`, `expected_output`, and evaluators, producing an `EvaluationReport`. Every evaluator subclasses `Evaluator` and returns bools as assertions, ints/floats as scores, or strs as labels. The same evaluators are reused online via the `@evaluate` decorator and `OnlineEvaluation` capability with sampling, background dispatch, and OTel `gen_ai.evaluation.result` events. See [[wiki/04-pydantic-evals|pydantic_evals]].
### Q5. How is the `docs/` corpus organized and what authoring rules govern it?
> [!tip]- Answer
> `docs/` holds 332 source files spanning task guides, per-provider `models/` setup pages, `api/` MkDocs `:::` stubs, and `harness/`, `realtime/`, `evals/`, `graph/`, `mcp/`, and `ui/` tracks, with `navigation.yml` as the sidebar map. Authoring rules require reference-style API links, admonitions over blockquotes, provider-agnostic guides with provider detail in `docs/models/{provider}.md`, and executable examples. Core guides cover five run methods plus dependencies, tools, toolsets, output, and message history. See [[wiki/05-docs|docs]].
### Q6. What does the `examples/` tree contain and how is its CLI used?
> [!tip]- Answer
> The tree is a runnable catalogue of complete programs: chat apps, multi-agent delegation flows, RAG/SQL/gen-UI apps, realtime voice and camera bridges, eval datasets, and a Slack lead-qualifier template. Seven AG-UI demos mount on one FastAPI server dispatched through `AGUIAdapter.dispatch_request`. The entry CLI runs an example module or copies files via `--copy-to`, with `-v/--version` printing the version. See [[wiki/06-examples|examples]].
### Q7. What testing philosophy and guards define the `tests/` suite?
> [!tip]- Answer
> Tests default to VCR-first verification through the public API against recorded cassettes, with every `async def` test auto-run via the anyio pytest plugin. `conftest.py` hard-disables live model requests, registers cost guards, and declares cache-prefix and realtime markers. Cassettes are scrubbed and URI-normalized, consecutive requests must extend the same cache prefix, and benchmarks run under CodSpeed on dedicated runners. See [[wiki/07-tests|tests]].
### Q8. What ships under `src/` and what safety defaults does the harness set?
> [!tip]- Answer
> `src/` holds `pydantic_ai_harness` (362 files: composable capabilities plus agent docs, examples, gh-aw engine, and integration tests) and `pydantic_clai2` (163 files: streaming terminal client), with core owning the agent loop and harness owning coding-agent tools, guardrails, memory, planning, and sub-agents. Packaged harnesses like `Coder` combine file tools, persistent shell, repo context, self-delegation, and output limits. `Shell` denies destructive commands and `FileSystem` defaults read-only patterns over `.git`, `.env`, keys, and secrets paths. See [[wiki/08-src|src]].
### Q9. What rules does the `agent_docs/` corpus impose on contributors?
> [!tip]- Answer
> `agent_docs/` is the agent-facing coding-guidelines corpus covering API design, style, concurrency, documentation, and `pydantic-ai-slim` ownership. Compatibility policy treats previously valid code needing modification as an impact requiring a label, release note, warning block, and API-check waiver. Concurrency rules require named teardown scopes with task groups over loose gathers, and docs rules demand one canonical home per fact with stable anchors registered in `navigation.yml`. See [[wiki/09-agent-docs|agent_docs]].
### Q10. What governance layer do the top-level files define?
> [!tip]- Answer
> The top level is a governance layer, not runtime code: git attributes marking generated workflow locks as linguist-generated, gitignore excluding build/env/cache state while preserving distributable skill files, and pre-commit pins for hooks, codespell, and zizmor plus local format/lint/cassette checks. `AGENTS.md` and `CLAUDE.md` share one contributor contract on quality bars, narrow scope, and backward compatibility, while `CITATION.cff` carries MIT citation metadata. See [[wiki/10-top-level-files|Top-Level-Files]].
### Q11. How does the `.github` automation layer intake, build, and guard work?
> [!tip]- Answer
> Issue intake is forced into bug, feature-request, and question structured forms with blank issues disabled. `ci.yml` starts with a `classify` job emitting change flags to skip unrelated jobs, and `pydantic-ai-*` agentic workflows are edited as `.md` sources compiled to never-hand-edited `.lock.yml` files. Triage scripts snapshot candidates, let the agent only classify, then revalidate and apply labels, while API-compatibility, HTTP-dependency, spend, and duration guards run as policy. See [[wiki/11-github|.github]].
### Q12. What do the key `scripts/` utilities check or generate?
> [!tip]- Answer
> `check_cassettes.py` matches every VCR cassette to a test via AST parsing and fails on orphans. The two review-context gatherers collect PR metadata, threads, related issues, and annotated diffs, with the newer script writing to the workspace root so the agent `Read` tool can reach it. `typecheck_changed.py` narrows Pyright to reachable files plus importers with per-worktree checkpoints, while other scripts audit time budgets and upload or verify provider test files. See [[wiki/12-scripts|Scripts]].
### Q13. What do the `.agents` skills require when adding models or shipping PRs?
> [!tip]- Answer
> The `.agents` directory holds nine SKILL.md playbooks plus a PR-label helper covering model additions, provider API features, partial-PR completion, docs parity, audits, and pushing commits. The `add-new-model` skill requires verifying the model id against the provider's live model-listing endpoint before coding. The `adding-a-provider-api-feature` skill reuses the existing cross-provider abstraction first, and the push skill keeps work open until CI is green with no unresolved comments. See [[wiki/13-agents|.agents]].
### Q14. What permissions and skills does `.claude` configure?
> [!tip]- Answer
> `.claude/settings.json` pre-approves read-only search and listing tools plus scoped `git`, `gh`, `uv`, and `make` commands. The `address-feedback` skill triages unresolved PR comments as fix, decline, escalate, or file with defects reproduced before fixing. The `pre-push-review` skill runs a local judgment review returning `file:line` findings without posting or modifying the branch, and the testing skill records and debugs VCR cassettes via record, verify-playback, and snapshot review. See [[wiki/14-claude|.claude]].
### Q15. What is `clai` and which modes does it expose?
> [!tip]- Answer
> `clai` (pronounced "clay") is a thin distributable CLI wrapper delegating entirely to `pydantic_ai._cli`. With no prompt it starts an interactive session supporting `/exit`, `/markdown`, `/multiline`, and `/cp`; with a positional prompt it runs one-shot mode. A `web` subcommand starts a browser chat server defaulting to `http://127.0.0.1:7932`, including serving an existing agent via `--agent`, and a pytest check keeps the README help section in sync. See [[wiki/15-clai|clai]].
### Q16. What two review rules and ignore policy does `.macroscope` set?
> [!tip]- Answer
> The first rule scopes findings to problems the PR's own added or changed lines create, treating a `+` line as introduced only when the same text is not deleted elsewhere in the diff, preferring not to flag when in doubt. The second rule requires every finding to rest on a verified fact about behavior, failures, or path resolution rather than inference. The ignore file replaces built-in defaults, keeps test code reviewed with `ignoreTests: false`, and adds recorded cassettes and compiled workflow locks. See [[wiki/16-macroscope|.macroscope]].
### Q17. Would you recommend keeping Gemini code review disabled for this repository, and why?
> [!tip]- Answer
> Yes, keep it disabled while Macroscope discipline, pre-push review, douwebot, and CI guards already cover review with stricter provenance rules. Re-enabling a parallel reviewer would add overlapping findings without the introduced-lines and verified-fact discipline this repo demands. Revisit only if a gap appears that existing reviewers provably miss. See [[wiki/17-gemini|.gemini]].
