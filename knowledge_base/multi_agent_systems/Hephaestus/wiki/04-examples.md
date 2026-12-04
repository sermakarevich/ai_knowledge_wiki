[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` component provides copy-paste starter artifacts — a demo PRD, provider-specific YAML configs, gitignore templates, and nine reusable sub-agent definitions — showing how to configure and extend Hephaestus.
## Key points
- `examples/PRD.md:416` defines a minimal React local-storage task app (add/view/delete) with Cypress E2E tests as the canonical tiny-workflow demo.
- `examples/azure_config_example.yaml:448` configures Hephaestus for Azure OpenAI exclusively, with `embedding_provider: "azure_openai"` and `default_provider: "azure_openai"` (`examples/azure_config_example.yaml:450-455`).
- `examples/google_config_example.yaml:1004` configures Hephaestus for Google AI Studio exclusively, with `embedding_model: "models/embedding-001"` and `default_model: "gemini-2.5-flash"` (`examples/google_config_example.yaml:1006-1011`).
- Both provider examples assign a different model per pipeline stage via `llm.model_assignments` (`task_enrichment`, `agent_monitoring`, `guardian_analysis`, `conductor_analysis`, `agent_prompts`) (`examples/azure_config_example.yaml:477` / `examples/google_config_example.yaml:1032`).
- Both provider examples pin matching embedding dimensions for Qdrant/dedup/ticket-tracking (3072 for Azure `text-embedding-3-large`, 768 for Google `embedding-001`) (`examples/azure_config_example.yaml:526` / `examples/google_config_example.yaml:1081`).
- `examples/.gitignore_template:352` and `examples/gitignore_example:916` ship the same 403-line gitignore with Hephaestus-specific (`hephaestus.db`, `qdrant_storage/`, `worktrees/`, `*_logs/`) and MCP/agent-worktree sections (`examples/.gitignore_template:353-366`).
- `examples/sub_agents/:1131` holds nine `model: inherit` sub-agent prompts (api-integration, database, debug, devops, code-reviewer, fastapi, frontend, docs-writer, test-automation), each mandating a phased workflow plus test evidence and an `agent_docs/` report.
---
## Demo PRD
Minimal one-page spec used as workflow input (`examples/PRD.md:416-418`):
```markdown
Simple react application that lets users save tasks in the browser's local storage - users can add, view, and delete tasks.
One page for all - super simple UI.
E2E tests using Cypress to ensure functionality works as expected.
```

## Provider config examples
Two full `hephaestus.yaml`-shaped templates sharing the same skeleton (`server`, `paths`, `git`, `llm`, `agents`, `vector_store`, `monitoring`, `mcp`, `task_deduplication`, `diagnostic_agent`, `ticket_tracking`) (`examples/azure_config_example.yaml:427-567` / `examples/google_config_example.yaml:984-1122`).

| Setting | Azure example | Google example |
|---|---|---|
| `llm.default_provider` / `default_model` | `azure_openai` / `gpt-4` (`examples/azure_config_example.yaml:454-455`) | `google_ai` / `gemini-2.5-flash` (`examples/google_config_example.yaml:1010-1011`) |
| `llm.embedding_model` | `text-embedding-3-large` (`examples/azure_config_example.yaml:450`) | `models/embedding-001` (`examples/google_config_example.yaml:1006`) |
| Provider auth | `api_key_env: "AZURE_OPENAI_API_KEY"`, `base_url: "https://YOUR-RESOURCE-NAME.openai.azure.com"`, `api_version: "2024-02-01"` (`examples/azure_config_example.yaml:467-469`) | `api_key_env: "GOOGLE_API_KEY"`, no base URL (`examples/google_config_example.yaml:1022-1023`) |
| Provider `models:` list | `gpt-4`, `gpt-35-turbo`, `text-embedding-3-large` (`examples/azure_config_example.yaml:470-473`) | `gemini-2.5-flash`, `gemini-2.5-flash-lite`, `gemini-1.5-pro`, `models/embedding-001` (`examples/google_config_example.yaml:1024-1028`) |
| `vector_store.embedding_dimension` | 3072 (`examples/azure_config_example.yaml:526`) | 768 (`examples/google_config_example.yaml:1081`) |
| `task_deduplication.batch_size` | 100 (`examples/azure_config_example.yaml:550`) | 100, noted "Google AI supports batches up to 100" (`examples/google_config_example.yaml:1105`) |
| Shared non-LLM defaults | `agents.default_cli_tool: "claude"`, `cli_model: "sonnet"` (`examples/azure_config_example.yaml:515-516`); `mcp.max_concurrent_agents: 6` (`examples/azure_config_example.yaml:541`); `diagnostic_agent.enabled: false` (`examples/azure_config_example.yaml:554`) | identical values (`examples/google_config_example.yaml:1070-1071`, `examples/google_config_example.yaml:1096`, `examples/google_config_example.yaml:1109`) |

Per-component model routing (verbatim keys, Azure values shown; Google swaps in Gemini models at `examples/google_config_example.yaml:1034-1066`):
```yaml
model_assignments:  # examples/azure_config_example.yaml:477
  task_enrichment: { provider: "azure_openai", model: "gpt-4", temperature: 0.7, max_tokens: 4000 }  # :479-483
  agent_monitoring: { provider: "azure_openai", model: "gpt-35-turbo", temperature: 0.3, max_tokens: 2000 }  # :486-490
  guardian_analysis: { provider: "azure_openai", model: "gpt-4", temperature: 0.5, max_tokens: 8000 }  # :493-497
  conductor_analysis: { provider: "azure_openai", model: "gpt-4", temperature: 0.4, max_tokens: 4000 }  # :500-504
  agent_prompts: { provider: "azure_openai", model: "gpt-4", temperature: 0.8, max_tokens: 4000 }  # :507-511
```

## Gitignore templates
`examples/.gitignore_template` (403 lines, `examples/.gitignore_template:6`) and `examples/gitignore_example` (403 lines, `examples/gitignore_example:570`) are identical content: Python/Node/IDE/OS boilerplate plus Hephaestus-specific tail (`examples/.gitignore_template:352-410`):
```
hephaestus.db
qdrant_storage/
worktrees/
agent_logs/
trajectory_logs/
monitoring_logs/
mcp_cache/
mcp_logs/
wt_*/
agent_worktrees/
vector_db/
chroma_db/
faiss_index/
```

## Sub-agent library
Nine prompts under `examples/sub_agents/` (`examples/sub_agents/api-integration-engineer.md:1131` through `examples/sub_agents/test-automation-engineer.md:2453`), all front-mattered with `name:`, `description:` (Task-tool routing + `<example>` blocks), `model: inherit`, and a `color:` (`examples/sub_agents/api-integration-engineer.md:1135-1139`, `examples/sub_agents/database-architect.md:1351-1355`, `examples/sub_agents/senior-code-reviewer.md:1745-1750`).

| File | Role / workflow |
|---|---|
| `api-integration-engineer.md` (213 lines, `examples/sub_agents/api-integration-engineer.md:1131`) | 6-phase REST/webhooks/OAuth integration; exponential-backoff retries; mandatory success/error/edge/network-failure tests; `agent_docs/` integration report (`examples/sub_agents/api-integration-engineer.md:1145-1310`) |
| `database-architect.md` (107 lines, `examples/sub_agents/database-architect.md:1348`) | Persona "Dr. Marcus Chen"; schema → reversible Alembic migration → EXPLAIN-tested queries → 7-section `agent_docs/` report (`examples/sub_agents/database-architect.md:1359-1430`) |
| `debug-troubleshoot-expert.md` (119 lines, `examples/sub_agents/debug-troubleshoot-expert.md:1459`) | 6-phase symptom→root-cause workflow; minimal fix; must re-pass failing scenario before `agent_docs/` writeup (`examples/sub_agents/debug-troubleshoot-expert.md:1481-1533`) |
| `devops-engineer.md` (156 lines, `examples/sub_agents/devops-engineer.md:1582`) | Docker/Compose/K8s/CI task flow; startup/network/volume/env/integration tests; `agent_docs/devops-[task]-[timestamp].md` with rollback procedure (`examples/sub_agents/devops-engineer.md:1596-1695`) |
| `senior-code-reviewer.md` (199 lines, `examples/sub_agents/senior-code-reviewer.md:1742`) | 6-phase review (readability, security, N+1/perf, errors, architecture, coverage) emitting CRITICAL/MAJOR/MINOR report with quality rating (`examples/sub_agents/senior-code-reviewer.md:1756-1908`) |
| `senior-fastapi-engineer.md` (163 lines, `examples/sub_agents/senior-fastapi-engineer.md:1945`) | FastAPI+Pydantic+async endpoint workflow; unit/integration/edge tests; doc naming `[task-id]-[brief-description].md` (`examples/sub_agents/senior-fastapi-engineer.md:1959-2070`) |
| `senior-frontend-engineer.md` (151 lines, `examples/sub_agents/senior-frontend-engineer.md:2112`) | React/Vite workflow with a11y/responsive/loading-error-empty states; `npm run type-check` + `npm run build` + browser verification (`examples/sub_agents/senior-frontend-engineer.md:2126-2233`) |
| `technical-documentation-writer.md` (182 lines, `examples/sub_agents/technical-documentation-writer.md:2267`) | Docs only after executing every command from clean state; copy-pasteable setup + expected output + troubleshooting (`examples/sub_agents/technical-documentation-writer.md:2289-2352`) |
| `test-automation-engineer.md` (113 lines, `examples/sub_agents/test-automation-engineer.md:2453`) | pytest AAA tests run ≥3× with `pytest tests/ -v --cov=src`; >80% coverage target; `agent_docs/test_automation_<timestamp>.md` proof log (`examples/sub_agents/test-automation-engineer.md:2511-2537`) |

Truncated in chunk, not guessed: the `description:` front-matter of `debug-troubleshoot-expert.md` (`examples/sub_agents/debug-troubleshoot-expert.md:1464`), `devops-engineer.md` (`examples/sub_agents/devops-engineer.md:1587`), and `technical-documentation-writer.md` (`examples/sub_agents/technical-documentation-writer.md:2272`) each hit a 2000-char line-truncation note, so their full routing examples are not visible here.

**Covers:** `examples/.gitignore_template`, `examples/gitignore_example`, `examples/PRD.md`, `examples/azure_config_example.yaml`, `examples/google_config_example.yaml`, `examples/sub_agents/api-integration-engineer.md`, `examples/sub_agents/database-architect.md`, `examples/sub_agents/debug-troubleshoot-expert.md`, `examples/sub_agents/devops-engineer.md`, `examples/sub_agents/senior-code-reviewer.md`, `examples/sub_agents/senior-fastapi-engineer.md`, `examples/sub_agents/senior-frontend-engineer.md`, `examples/sub_agents/technical-documentation-writer.md`, `examples/sub_agents/test-automation-engineer.md`
