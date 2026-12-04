> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# config

**In one sentence:** The `config/` component seeds the CAIPE UI from versioned YAML files whose entities are reconciled into MongoDB as config-driven records on every startup.

## Key points

- `config/app-config.yaml` is the committed example/template seed file mounted via `CAIPE_APP_CONFIG_FILE`, falling back to this template by default (`config/app-config.yaml:4-5`).
- Local development overrides the seed by copying it to gitignored `config/app-config.local.yaml` and setting `CAIPE_APP_CONFIG_FILE=./config/app-config.local.yaml` (`config/app-config.yaml:8-11`, `config/app-config.local.yaml.example:4-5`).
- Entities declared in app-config are "config-driven": upserted into MongoDB on every restart with `config_driven=true`, not editable/deletable via the UI, with stale entries cleaned up (`config/app-config.yaml:19-22`).
- In Kubernetes the file is not used; Helm resolves the `appConfig.*` values block (`applications/caipe/dev/a/values.yaml → appConfig`) into the mounted ConfigMap, while Docker Compose expands `${VAR:-default}` at load time (`config/app-config.yaml:15-17`, `config/app-config.yaml:24-26`).
- At least one `models` entry is required for AI Assist (Skill description / `SKILL.md` generation, Dynamic Agents builder), with `model_id` format tied to `provider` and no `bedrock/` prefix for `aws-bedrock` (`config/app-config.yaml:29-35`).
- Default seed contents are four models, empty `mcp_servers: []`, empty `agents: []`, one `workflow_configs` entry (`wf-movie-guessing`), and empty `rag_sources: []` (`config/app-config.yaml:41-44`, `config/app-config.yaml:77`, `config/app-config.yaml:100`, `config/app-config.yaml:113-114`, `config/app-config.yaml:154`).
- `config/slack-bot-config.yaml` maps Slack channel IDs to allowed agents and is mounted at `/etc/caipe/bot-config.yaml` only when the Helm value `botConfig` is non-empty; the bot ignores unlisted channels (`config/slack-bot-config.yaml:3-8`, `config/slack-bot-config.yaml:17-18`).

---

## App seed template (`app-config.yaml`)

Committed template for the application seed; the compose stack mounts the file pointed to by `CAIPE_APP_CONFIG_FILE` (set in `.env`), defaulting to this file (`config/app-config.yaml:4-5`):

```yaml
#   cp config/app-config.yaml config/app-config.local.yaml
#   # then in .env:  CAIPE_APP_CONFIG_FILE=./config/app-config.local.yaml
```

`config/*.local.yaml` is gitignored (`config/app-config.yaml:13`).

Reconciliation rule (verbatim, `config/app-config.yaml:19-22`):

```yaml
# Entities defined here are "config-driven": they are upserted into
# MongoDB on every restart, marked config_driven=true, and cannot be
# edited/deleted via the UI. Stale entries (removed from this file)
# are automatically cleaned up.
```

Variable expansion rule (verbatim, `config/app-config.yaml:24-26`):

```yaml
# In Docker Compose, ${VAR:-default} syntax is expanded at
# load time. In Kubernetes, Helm resolves values before creating the
# ConfigMap, so the mounted YAML contains literal values.
```

### Models

Requires at least one model for AI Assist; `model_id` must match the provider's expectation and `provider` must be a supported binding (`config/app-config.yaml:29-31`, `config/app-config.yaml:40`):

```yaml
#   aws-bedrock  → raw Bedrock modelId, e.g. "global.anthropic.claude-sonnet-4-6"
#                  (NO "bedrock/" prefix — the model id is passed straight
#                  to boto3 and Bedrock will reject a prefixed string).
#   openai       → OpenAI model name, e.g. "gpt-4o"
#   azure-openai → Azure deployment name (matches AZURE_OPENAI_DEPLOYMENT)
#   anthropic-claude → Anthropic model id, e.g. "claude-sonnet-4-5"
```

| `model_id` | `name` | `provider` | Notes (`config/app-config.yaml:45-60`) |
|---|---|---|---|
| `global.anthropic.claude-haiku-4-5-20251001-v1:0` | `Claude Haiku 4.5 (Bedrock)` | `aws-bedrock` | Default; fast/efficient |
| `global.anthropic.claude-sonnet-4-6` | `Claude Sonnet 4.6 (Bedrock)` | `aws-bedrock` | — |
| `global.anthropic.claude-sonnet-4-5-20250929-v1:0` | `Claude Sonnet 4.5 (Bedrock)` | `aws-bedrock` | — |
| `bedrock/global.anthropic.claude-haiku-4-5-20251001-v1:0` | `Claude Haiku 4.5 (via proxy)` | `openai` | Via OpenAI-compatible proxy |

Bedrock entries require `AWS_REGION` plus AWS credentials (env or `AWS_PROFILE`) on the `dynamic-agents` container and mirror `platform-apps-deployment caipe/dev` (`config/app-config.yaml:43-44`). Azure OpenAI entries are commented out and `model_id` must match the Azure deployment name (`config/app-config.yaml:62-63`):

```yaml
# - model_id: "gpt-4o"
#   name: "GPT-4o (Azure)"
#   provider: "azure-openai"
#   description: "GPT-4o via Azure OpenAI"
# - model_id: "gpt-4o-mini"
#   name: "GPT-4o Mini (Azure)"
#   provider: "azure-openai"
#   description: "Fast, cost-effective GPT-4o Mini via Azure OpenAI"
```

### MCP servers

Supported transports are `"http"` (streamable HTTP), `"sse"`, `"stdio"` (`config/app-config.yaml:74`); in compose dev set the corresponding env var such as `ARGOCD_MCP_URL` when those services run locally (`config/app-config.yaml:75-76`). The default is empty with three commented examples (`config/app-config.yaml:77-95`):

| `id` | `transport` | `endpoint` (`config/app-config.yaml:78-95`) |
|---|---|---|
| `github` | `http` | `${GITHUB_MCP_URL:-http://localhost:8082}` |
| `argocd` | `http` | `${ARGOCD_MCP_URL:-http://localhost:18002/mcp}` |
| `knowledge-base` | `http` | `${RAG_SERVER_MCP_URL:-http://localhost:9446/mcp}` |

Each example carries `name`, `description`, and `enabled: true` (`config/app-config.yaml:78-95`).

### Agents

Pre-seeded dynamic agents; UI-created agents are stored separately with `config_driven=false` and remain editable (`config/app-config.yaml:98-100`). Default is `agents: []` with one commented template (`config/app-config.yaml:100-111`):

```yaml
# - id: "default-agent"
#   name: "Default Agent"
#   description: "General-purpose assistant"
#   system_prompt: "You are a helpful assistant."
#   model_id: "gpt-4o"
#   model_provider: "azure-openai"
#   visibility: "global"
#   allowed_tools: {}
#   subagents: []
#   enabled: true
```

### Workflow configs

One seeded workflow, `wf-movie-guessing` / `Movie guessing workflow` / `Guesses a movie based on genre & decade` with `visibility: "global"` (`config/app-config.yaml:113-117`):

| # | `display_text` | `agent_id` | `on_error` (`config/app-config.yaml:118-148`) |
|---|---|---|---|
| 1 | `Ask questions` | `dynamic-agent-1774287013861` | `abort` |
| 2 | `Name a movie` | `dynamic-agent-1773833968652` | `abort` |
| 3 | `Send message` | `agent-webex-messaging-agent` | `abort` |
| 4 | `Evaluate` | `security-audit-agent` | `abort` |

Step bodies (verbatim excerpts, `config/app-config.yaml:118-148`):

```yaml
- type: step
  display_text: Ask questions
  agent_id: dynamic-agent-1774287013861
  prompt: |-
    Ask the user following questions:
    1. Name a decade (e.g. 80s, 90s, 2000s)
    2. Give them options for genres [Action, Comedy, Sci-Fi, Horror]

    Echo the choices in a file called "choices.txt"
  on_error: abort
- type: step
  display_text: Name a movie
  agent_id: dynamic-agent-1773833968652
  prompt: |-
    Read choices.txt and tell me a movie title that matches the choices.
    If you cant think of one, say None exist. Write the movie title in to movie_title.txt
  on_error: abort
- type: step
  display_text: Send message
  agent_id: agent-webex-messaging-agent
  prompt: Read the movie_title.txt, and send me a message
  on_error: abort
- type: step
  display_text: Evaluate
  agent_id: security-audit-agent
  prompt: |-
    Can you evaluate the workflow and see if all went well? if so just say so
    and end, if anything seems suspicious, then raise an error using error
    file instructions
  on_error: abort
```

### RAG datasources

Declared datasources are seeded into the same store used by the UI, appear view-only, and stay managed by this file, while connector credentials come from each ingestor's environment or secret (`config/app-config.yaml:151-154`). Default is `rag_sources: []` with five commented source templates (`config/app-config.yaml:154-201`):

| `source_type` | Key parameters (`config/app-config.yaml:155-201`) |
|---|---|
| `slack_channel` | `channel_id`, `name`, `description`, `lookback_days`, `include_bots`, `owner_team`, `search_with_teams`, `visibility`, `default_chunk_size`, `default_chunk_overlap`, `reload_interval` |
| `confluence_space` | `space_key`, `start_page_url`, `name`, `search_with_teams`, `get_child_pages`, `allowed_title_patterns`, `denied_title_patterns` |
| `jira_project` | `project_key`, `source_slug`, `name`, `search_with_teams`, `jql`, `include_comments`, `include_links`, `custom_fields` |
| `web_url` | `url`, `name`, `search_with_teams`, `settings.crawl_mode`, `settings.max_pages`, `settings.respect_robots_txt` |
| `webex_space` | `space_id`, `name`, `search_with_teams`, `include_bots` |

## Local override template (`app-config.local.yaml.example`)

Same schema as `config/app-config.yaml`; entities here override/replace the shared defaults and are reconciled on every Next.js startup with additions upserted and removals cleaned up (`config/app-config.local.yaml.example:12-14`). Setup (verbatim, `config/app-config.local.yaml.example:3-10`):

```yaml
# Usage:
#   1. Copy to config/app-config.local.yaml (gitignored).
#   2. Export CAIPE_APP_CONFIG_FILE=./config/app-config.local.yaml before
#      `docker compose --profile caipe-ui up` so compose mounts this file
#      instead of the shared default. See docker-compose.dev.yaml line ~1232.
#   3. For host-running Next.js (`npm run dev` in ui/), point ui/.env.local's
#      APP_CONFIG_PATH at this file (relative to ui/, e.g.
#      `APP_CONFIG_PATH=../config/app-config.local.yaml`).
```

Shipped example content pins one Bedrock model for fast iteration and empties the other lists (`config/app-config.local.yaml.example:16-25`):

```yaml
models:
  # Example: pin a single Bedrock model for fast iteration.
  - model_id: "global.anthropic.claude-haiku-4-5-20251001-v1:0"
    name: "Claude Haiku 4.5 (Bedrock)"
    provider: "aws-bedrock"
    description: "Local default — fast/cheap for AI Assist iteration"

mcp_servers: []

agents: []
```

## Slack bot channel config (`slack-bot-config.yaml`)

Channel allowlist example mounted at `/etc/caipe/bot-config.yaml` when `botConfig` is non-empty; each top-level key is a Slack channel ID and the bot only interacts with listed channels (`config/slack-bot-config.yaml:3-8`, `config/slack-bot-config.yaml:17-18`):

```yaml
C0EXAMPLE01:
  name: "#general"
  agents:
    - agent_id: "my-custom-agent"
      users:
        enabled: true
        listen: "mention"        # "mention" (default) | "message" | "all"
        overthink:
          enabled: false
      bots:
        enabled: false
        listen: "message"        # "message" (default) | "mention" | "all"
        # bot_list: ["AlertBot"]
      # escalation:
      #   users: ["U_ONCALL1"]
      #   emoji: { enabled: false, name: "rotating_light" }
```

| Flag path | Values (`config/slack-bot-config.yaml:19-26`) |
|---|---|
| `users.listen` | `"mention"` (default) \| `"message"` \| `"all"` |
| `users.overthink.enabled` | `false` in example |
| `bots.listen` | `"message"` (default) \| `"mention"` \| `"all"` |
| `bots.bot_list` | Commented example `["AlertBot"]` |
| `escalation` | Commented `users: ["U_ONCALL1"]`, `emoji: { enabled: false, name: "rotating_light" }` |

No truncated files were noted in the chunk; all three source files were present.

**Covers:** `config/app-config.yaml`, `config/app-config.local.yaml.example`, `config/slack-bot-config.yaml`
