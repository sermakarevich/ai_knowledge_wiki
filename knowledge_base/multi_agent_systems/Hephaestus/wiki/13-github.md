> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github` component standardizes contributor intake and docs publishing via GitHub funding metadata, six structured issue forms, and a Pages deployment workflow.
## Key points
- Declares GitHub Sponsors funding target as `github: [Ido-Levi]` in `.github/FUNDING.yml:11`.
- Provides six issue forms under `.github/ISSUE_TEMPLATE/` — `agent_behavior.yml`, `bug_report.yml`, `documentation.yml`, `feature_request.yml`, `performance.yml`, `setup_help.yml` — each with `name`, `description`, `labels`, and `body` fields (`.github/ISSUE_TEMPLATE/agent_behavior.yml:17-20`, `.github/ISSUE_TEMPLATE/bug_report.yml:120-122`).
- Routes agent/Guardian coordination problems through `agent_behavior.yml`, with required `behavior`, `issue_type`, and `workflow` fields plus Guardian/trajectory context (`.github/ISSUE_TEMPLATE/agent_behavior.yml:26-65`).
- Routes defects through `bug_report.yml`, requiring `description`, `reproduce`, `expected`, `actual`, `environment`, and a `component` dropdown covering spawning, Guardian, tasks, tickets, memory/RAG, worktrees, frontend, and MCP server (`.github/ISSUE_TEMPLATE/bug_report.yml:129-207`).
- Routes enhancements through `feature_request.yml` with required `problem`, `solution`, `component`, and `priority` fields, where priority is one of Nice to have / Would be helpful / Important for my workflow / Blocking my use case (`.github/ISSUE_TEMPLATE/feature_request.yml:310-379`).
- Routes performance and setup problems through dedicated forms: `performance.yml` requires issue type, description, and metrics (`.github/ISSUE_TEMPLATE/performance.yml:401-427`), while `setup_help.yml` requires the failing stage, steps taken, and environment (`.github/ISSUE_TEMPLATE/setup_help.yml:500-565`).
- Publishes the Docusaurus site via `deploy-docs.yml` as a two-job `build` → `deploy` Pages pipeline triggered on `push` to `main` for `website/**` paths plus manual `workflow_dispatch` (`.github/workflows/deploy-docs.yml:596-605`).
---
## Funding
Single-platform funding pointer, no other providers configured:

```yaml
# These are supported funding model platforms

github: [Ido-Levi]
```
Source: `.github/FUNDING.yml:9-11`.

## Issue templates
All six forms are GitHub issue-form YAML with top-level `name`, `description`, `labels`, and `body` list (e.g. `.github/ISSUE_TEMPLATE/agent_behavior.yml:17-20`, `.github/ISSUE_TEMPLATE/bug_report.yml:120-122`).

| File | `name` | Default `labels` |
|---|---|---|
| `.github/ISSUE_TEMPLATE/agent_behavior.yml:17-19` | `🤖 Agent Behavior Issue` | `["agent-behavior", "needs-triage"]` |
| `.github/ISSUE_TEMPLATE/bug_report.yml:120-122` | `🐛 Bug Report` | `["bug", "needs-triage"]` |
| `.github/ISSUE_TEMPLATE/documentation.yml:224-226` | `📚 Documentation Issue` | `["documentation", "needs-triage"]` |
| `.github/ISSUE_TEMPLATE/feature_request.yml:301-303` | `✨ Feature Request` | `["enhancement", "needs-triage"]` |
| `.github/ISSUE_TEMPLATE/performance.yml:392-394` | `⚡ Performance Issue` | `["performance", "needs-triage"]` |
| `.github/ISSUE_TEMPLATE/setup_help.yml:490-492` | `⚙️ Setup/Configuration Help` | `["help-wanted", "setup"]` |

### agent_behavior.yml
Collects multi-agent failure context. Required inputs (`validations: required: true`): `behavior` textarea (`.github/ISSUE_TEMPLATE/agent_behavior.yml:26-35`), `issue_type` dropdown (`.github/ISSUE_TEMPLATE/agent_behavior.yml:37-53`), and `workflow` textarea (`.github/ISSUE_TEMPLATE/agent_behavior.yml:55-65`). Optional-but-structured follow-ups: `trajectory` (`.github/ISSUE_TEMPLATE/agent_behavior.yml:67-74`), `guardian_analysis` with `render: shell` (`.github/ISSUE_TEMPLATE/agent_behavior.yml:76-85`), `phase_instructions` (`.github/ISSUE_TEMPLATE/agent_behavior.yml:87-97`), `logs` with `render: shell` (`.github/ISSUE_TEMPLATE/agent_behavior.yml:99-104`), and a `checks` checkbox group (`.github/ISSUE_TEMPLATE/agent_behavior.yml:106-114`).

`issue_type` options (`.github/ISSUE_TEMPLATE/agent_behavior.yml:41-51`):

| Options |
|---|
| Agents stuck/not progressing |
| Guardian false positives (steering when not needed) |
| Guardian not intervening when should |
| Agents duplicating work |
| Agents ignoring phase instructions |
| Task spawning issues |
| Agents drifting from goals |
| Memory/context issues |
| Coordination conflicts |
| Other |

Verbatim field header example:

```yaml
  - type: textarea
    id: behavior
    attributes:
      label: Observed Behavior
      description: What are the agents doing (or not doing)?
```
Source: `.github/ISSUE_TEMPLATE/agent_behavior.yml:26-30`.

### bug_report.yml
Required fields: `description` (`.github/ISSUE_TEMPLATE/bug_report.yml:129-136`), `reproduce` (`.github/ISSUE_TEMPLATE/bug_report.yml:138-149`), `expected` (`.github/ISSUE_TEMPLATE/bug_report.yml:151-158`), `actual` (`.github/ISSUE_TEMPLATE/bug_report.yml:160-167`), `environment` (`.github/ISSUE_TEMPLATE/bug_report.yml:179-191`), and `component` dropdown (`.github/ISSUE_TEMPLATE/bug_report.yml:193-208`). Non-required: `logs` with `render: shell` (`.github/ISSUE_TEMPLATE/bug_report.yml:169-177`) and pre-submission `checks` (`.github/ISSUE_TEMPLATE/bug_report.yml:210-218`).

`component` options (`.github/ISSUE_TEMPLATE/bug_report.yml:197-206`):

| Options |
|---|
| Agent spawning/lifecycle |
| Guardian monitoring |
| Task creation/management |
| Ticket system |
| Memory/RAG system |
| Git worktrees |
| Frontend UI |
| MCP server |
| Not sure |

### documentation.yml
Required: `issue_type` dropdown (`.github/ISSUE_TEMPLATE/documentation.yml:233-245`), `location` (`.github/ISSUE_TEMPLATE/documentation.yml:247-257`), and `problem` (`.github/ISSUE_TEMPLATE/documentation.yml:259-269`). Optional: `suggestion` (`.github/ISSUE_TEMPLATE/documentation.yml:271-281`), `context` (`.github/ISSUE_TEMPLATE/documentation.yml:283-288`), and `contribution` checkbox offering doc PR help (`.github/ISSUE_TEMPLATE/documentation.yml:290-295`).

`issue_type` options (`.github/ISSUE_TEMPLATE/documentation.yml:237-243`): Missing documentation, Unclear/confusing documentation, Incorrect/outdated documentation, Broken links, Missing examples, Need more detail.

### feature_request.yml
Required: `problem` (`.github/ISSUE_TEMPLATE/feature_request.yml:310-319`), `solution` (`.github/ISSUE_TEMPLATE/feature_request.yml:321-332`), `component` dropdown (`.github/ISSUE_TEMPLATE/feature_request.yml:351-367`), and `priority` dropdown (`.github/ISSUE_TEMPLATE/feature_request.yml:369-379`). Optional: `alternatives` (`.github/ISSUE_TEMPLATE/feature_request.yml:334-339`), `implementation` (`.github/ISSUE_TEMPLATE/feature_request.yml:341-349`), and `contribution` checkbox (`.github/ISSUE_TEMPLATE/feature_request.yml:381-386`).

| Field | Options |
|---|---|
| `component` (`.github/ISSUE_TEMPLATE/feature_request.yml:355-365`) | Agent coordination; Workflow phases; Guardian/Conductor monitoring; Task/Ticket system; Memory/Knowledge sharing; Git worktrees; Frontend UI; Configuration; Documentation; Multiple areas |
| `priority` (`.github/ISSUE_TEMPLATE/feature_request.yml:373-377`) | Nice to have; Would be helpful; Important for my workflow; Blocking my use case |

### performance.yml
Required: `issue_type` dropdown (`.github/ISSUE_TEMPLATE/performance.yml:401-416`) and `description` textarea (`.github/ISSUE_TEMPLATE/performance.yml:418-427`). Non-required context: `metrics`, `workflow`, `environment`, `logs` (`render: shell`), and `checks` (`.github/ISSUE_TEMPLATE/performance.yml:429-484`).

`issue_type` options (`.github/ISSUE_TEMPLATE/performance.yml:405-414`): Slow agent response/execution, High memory usage, Memory leak, High CPU usage, Slow database queries, Slow Qdrant searches, Frontend lag/slow rendering, API endpoint timeouts, Other.

### setup_help.yml
Required: `issue` textarea (`.github/ISSUE_TEMPLATE/setup_help.yml:499-508`), `setup_stage` dropdown (`.github/ISSUE_TEMPLATE/setup_help.yml:510-525`), `steps_taken` (`.github/ISSUE_TEMPLATE/setup_help.yml:527-539`), and `environment` (`.github/ISSUE_TEMPLATE/setup_help.yml:553-565`). Non-required: `error_message` with `render: shell` (`.github/ISSUE_TEMPLATE/setup_help.yml:541-551`), `config_files` with `render: yaml` (`.github/ISSUE_TEMPLATE/setup_help.yml:567-581`), and setup `checks` (`.github/ISSUE_TEMPLATE/setup_help.yml:583-590`).

`setup_stage` options (`.github/ISSUE_TEMPLATE/setup_help.yml:514-523`): Initial installation (pip install); Environment configuration (.env); Database initialization; MCP server setup; Claude Code integration; Qdrant connection; Frontend setup; Running first workflow; Other.

## Docs deployment workflow
`deploy-docs.yml` deploys Docusaurus to GitHub Pages (`.github/workflows/deploy-docs.yml:596`):

```yaml
name: Deploy Docusaurus to GitHub Pages

on:
  push:
    branches:
      - main
    paths:
      - 'website/**'
      - '.github/workflows/deploy-docs.yml'
  workflow_dispatch:
```
Source: `.github/workflows/deploy-docs.yml:596-605`.

| Key | Value |
|---|---|
| `permissions.contents` (`.github/workflows/deploy-docs.yml:607-608`) | `read` |
| `permissions.pages` (`.github/workflows/deploy-docs.yml:609`) | `write` |
| `permissions.id-token` (`.github/workflows/deploy-docs.yml:610`) | `write` |
| `concurrency.group` (`.github/workflows/deploy-docs.yml:612-613`) | `"pages"` |
| `concurrency.cancel-in-progress` (`.github/workflows/deploy-docs.yml:614`) | `false` |
| `build.runs-on` / workdir (`.github/workflows/deploy-docs.yml:617-621`) | `ubuntu-latest`, `working-directory: website` |
| Node setup (`.github/workflows/deploy-docs.yml:626-631`) | `actions/setup-node@v4`, `node-version: '20'`, cache `npm` at `website/package-lock.json` |
| Build steps (`.github/workflows/deploy-docs.yml:623-642`) | `actions/checkout@v4` → `npm ci` → `npm run build` → `actions/upload-pages-artifact@v3` with `path: website/build` |
| `deploy` job (`.github/workflows/deploy-docs.yml:644-653`) | `runs-on: ubuntu-latest`, `needs: build`, environment `github-pages`, `actions/deploy-pages@v4` |

**Covers:** `.github/FUNDING.yml`, `.github/ISSUE_TEMPLATE/agent_behavior.yml`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/documentation.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/performance.yml`, `.github/ISSUE_TEMPLATE/setup_help.yml`, `.github/workflows/deploy-docs.yml`
