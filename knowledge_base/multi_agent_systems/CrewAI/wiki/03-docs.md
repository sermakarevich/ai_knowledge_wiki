[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** `docs/` is the versioned, localized Mintlify documentation corpus for CrewAI — landing pages, concept guides, learn recipes, tool references, MCP/observability pages, the AMP REST API reference backed by OpenAPI specs, and per-release snapshots plus changelogs.
## Key points
- `docs/` holds 31119 source files, almost all `.mdx` (30945) plus 172 `.yaml` OpenAPI specs and 2 `.js` tracking scripts (`docs/common-room-tracking.js`, `docs/reo-tracking.js`) (`03-docs.md:5`, `03-docs.md:7-27`).
- The live tree is `docs/edge/` (771 files) with four locales `en` (8292 files corpus-wide), `ko` (7725), `pt-BR` (7723), `ar` (7204); every release `v1.10.0`–`v1.15.25` is snapshotted under `docs/vX.Y.Z/` (512–772 files each) (`03-docs.md:30074-30257`, `03-docs.md:65781`, `03-docs.md:127555`).
- The English entry `docs/edge/en/index.mdx` (160 lines) declares `title: "CrewAI Documentation"`, `mode: "wide"` and routes Get started / Build the basics / Enterprise journey via `CardGroup` links to `/en/quickstart`, `/en/concepts/agents`, `/en/concepts/flows` (`docs/edge/en/index.mdx:41378-41499`).
- The AMP REST reference is five `.mdx` stubs per locale (`inputs`, `introduction`, `kickoff`, `resume`, `status`) whose frontmatter delegates rendering to `openapi: "/enterprise-api.en.yaml GET /inputs"` (and `POST /kickoff`, `POST /resume`, `GET /status/{kickoff_id}`) with `mode: "wide"` (`docs/edge/ar/api-reference/inputs.mdx:29-38`, `docs/edge/ar/api-reference/kickoff.mdx:180-189`, `docs/edge/en/api-reference/status.mdx:30247-30256`).
- The machine-readable contract is `docs/edge/enterprise-api.base.yaml` (571 lines): `openapi: 3.0.3`, `info.title: CrewAI AMP API`, `security: BearerAuth`, `servers: https://your-actual-crew-name.crewai.com`, paths `/inputs` (`getRequiredInputs`) and `/kickoff` (`startCrewExecution`) with `401`/`404`/`500` refs (`docs/edge/enterprise-api.base.yaml:65781-65900`).
- Concept pages define the agent capability taxonomy (action capabilities `tools=[]`/`mcps=[]`/`apps=[]` vs context capabilities `skills=[]`/`knowledge_sources=[]`) and the full `Agent(...)` parameter table (`role`, `goal`, `backstory`, `llm`, `max_iter=20`, `max_retry_limit=2`, `code_execution_mode="safe"`, `respect_context_window=True`) (`docs/edge/ar/concepts/agent-capabilities.mdx:587-737`, `docs/edge/ar/concepts/agents.mdx:739-811`).
- The introduction page documents the crew lifecycle `GET /inputs` → `POST /kickoff` → `GET /status/{kickoff_id}`, `Authorization: Bearer YOUR_CREW_TOKEN` auth, per-crew base URL `https://your-crew-name.crewai.com`, and the HTTP error table (`200`/`400`/`401`/`404`/`422`/`500`) (`docs/edge/ar/api-reference/introduction.mdx:40-178`).
- Large bodies are truncated in this chunk: 4257 of 31119 file blocks end with `... (truncated, N more characters)`, e.g. both changelogs (`docs/edge/ar/changelog.mdx:213`, `docs/edge/en/changelog.mdx:30258`), `flows`, `knowledge`, `llms`, `memory`, `tasks` concept pages — only their frontmatter plus excerpt is citable here (`03-docs.md:213`, `03-docs.md:30258`, `03-docs.md:2738-3834`).
---
## Site entry and chrome
Landing pages `docs/index.mdx` (230 lines) and `docs/edge/en/index.mdx` (160 lines) share frontmatter, verbatim (`docs/edge/en/index.mdx:41378-41386`):

```
---
title: "CrewAI Documentation"
description: "Build collaborative AI agents, crews, and flows — production ready from day one."
icon: "house"
mode: "wide"
---
```

Hero copy is `Ship multi‑agent systems with confidence` plus `Design agents, orchestrate crews, and automate flows with guardrails, memory, knowledge, and observability baked in`, with buttons `Get started` (`/en/quickstart`), `View changelog`, `API Reference` and a `Copy instructions for coding agents` prompt prescribing `Python >=3.10 and <3.14`, `uv tool install crewai`, `CREWAI_DMN=true crewai create`, `crewai install` / `crewai run` (`docs/edge/en/index.mdx:41401-41467`).

Get-started cards link Introduction / Installation / Quickstart; Build-the-basics cards link Agents / Flows / Tasks & Processes (`docs/edge/en/index.mdx:41473-41499`).

**Covers:** `docs/index.mdx`, `docs/edge/en/index.mdx`, `docs/edge/en/installation.mdx`, `docs/edge/en/introduction.mdx`, `docs/edge/en/quickstart.mdx`

## API reference and OpenAPI spec
One stub per endpoint per locale; verbatim frontmatter (`docs/edge/ar/api-reference/inputs.mdx:29-38`):

```
---
title: "GET /inputs"
description: "الحصول على المدخلات المطلوبة لطاقمك"
openapi: "/enterprise-api.en.yaml GET /inputs"
mode: "wide"
---
```

The other three stubs follow the same shape: `title: "POST /kickoff"` + `openapi: "/enterprise-api.en.yaml POST /kickoff"` (`docs/edge/ar/api-reference/kickoff.mdx:180-189`), `title: "POST /resume"` + `openapi: "/enterprise-api.en.yaml POST /resume"` (`docs/edge/ar/api-reference/resume.mdx:191-200`), `title: "GET /status/{kickoff_id}"` + `openapi: "/enterprise-api.en.yaml GET /status/{kickoff_id}"` (`docs/edge/ar/api-reference/status.mdx:202-211`).

`docs/edge/ar/api-reference/introduction.mdx` (136 lines) is the only prose page in the section (`docs/edge/ar/api-reference/introduction.mdx:40-178`): four-step `<Steps>` (Bearer from Status tab → `GET /inputs` → `POST /kickoff` returning `kickoff_id` → `GET /status/{kickoff_id}`), auth sample `curl -H "Authorization: Bearer YOUR_CREW_TOKEN" https://your-crew-url.crewai.com/inputs`, and two tables:

| نوع الرمز | النطاق | حالة الاستخدام |
|---|---|---|
| **Bearer Token** | وصول على مستوى المؤسسة | عمليات الطاقم الكاملة، مثالي للتكامل بين الخوادم |
| **User Bearer Token** | وصول محدد بالمستخدم | صلاحيات محدودة، مناسب للعمليات الخاصة بالمستخدم |

| الكود | المعنى |
|---|---|
| `200` | نجاح |
| `400` | طلب غير صالح |
| `401` | غير مصرّح - رمز bearer غير صالح |
| `404` | غير موجود |
| `422` | خطأ في التحقق - مدخلات مطلوبة مفقودة |
| `500` | خطأ في الخادم |

Each crew has its own base URL `https://your-crew-name.crewai.com`, and endpoint pages run in reference mode (no live Send button) with cURL/Python/JS samples (`docs/edge/ar/api-reference/introduction.mdx:96-159`).

The backing spec `docs/edge/enterprise-api.base.yaml` (571 lines, plus per-locale `enterprise-api.en/ko/pt-BR.yaml` copies) opens verbatim (`docs/edge/enterprise-api.base.yaml:65781-65838`):

```yaml
openapi: 3.0.3
info:
  title: CrewAI AMP API
  description: |
    REST API for interacting with your deployed CrewAI crews on CrewAI AMP.
  version: 1.0.0
servers:
  - url: https://your-actual-crew-name.crewai.com
security:
  - BearerAuth: []
paths:
  /inputs:
    get:
      summary: Get Required Inputs
      operationId: getRequiredInputs
  /kickoff:
    post:
      summary: Start Crew Execution
      operationId: startCrewExecution
```

`GET /inputs` returns `inputs: ["budget", "interests", "duration", "age"]` (travel-crew example) and reuses `#/components/responses/UnauthorizedError|NotFoundError|ServerError` (`docs/edge/enterprise-api.base.yaml:65839-65896`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/api-reference/`, `docs/edge/enterprise-api.{base,en,ko,pt-BR}.yaml`

## Concepts
`docs/edge/en/concepts/` holds 22 pages (en; 21 each for ar/ko/pt-BR): `agent-capabilities`, `agents` (727 lines en), `checkpointing`, `cli`, `collaboration`, `crews`, `event-listener`, `files`, `flows`, `knowledge`, `llms`, `memory`, `planning`, `processes`, `production-architecture`, `reasoning`, `skills`, `streaming` (en-only), `tasks`, `testing`, `tools`, `training` (`03-docs.md:30613-35896`).

`agent-capabilities.mdx` frontmatter is `description: "فهم الطرق الخمس لتوسيع وكلاء CrewAI: الأدوات، MCP، التطبيقات، المهارات، والمعرفة."` and splits five capabilities into action (`tools`, MCP servers, `apps` → unified `BaseTool` list) vs context (`skills`, knowledge → injected guidance), with dispatch table `tools=[SerperDevTool()]` → web search, `mcps=["https://api.example.com/sse"]`, `apps=["gmail"]`, `skills=["./skills/code-review"]`, `knowledge_sources=[pdf_source]` (`docs/edge/ar/concepts/agent-capabilities.mdx:587-671`).

Comparison table headers are `الأدوات | MCP | التطبيقات | المهارات | المعرفة` with rows `يمنح الوكيل إجراءات ✅/✅/✅/❌/❌`, `يُعيَّن على Agent: tools=[] | mcps=[] | apps=[] | skills=[] | knowledge_sources=[]`, Crew-level `skills=[] | knowledge_sources=[]` only (`docs/edge/ar/concepts/agent-capabilities.mdx:705-716`).

`agents.mdx` parameter table (verbatim names) lists `role: str`, `goal: str`, `backstory: str`, `llm: Union[str, LLM, Any]` (default `OPENAI_MODEL_NAME` or `gpt-4`), `tools: List[BaseTool]`, `function_calling_llm`, `max_iter: int = 20`, `max_rpm`, `max_execution_time`, `verbose: bool = False`, `allow_delegation: bool = False`, `step_callback`, `cache: bool = True`, `system_template`, `prompt_template`, `response_template`, `allow_code_execution: bool = False`, `max_retry_limit: int = 2`, `respect_context_window: bool = True`, `code_execution_mode: Literal["safe", "unsafe"] = 'safe'`, `multimodal: bool = False`, `inject_date: bool = False`, `date_format: str = "%Y-%m-%d"`, `reasoning: bool = False`, `max_reasoning_attempts`, `embedder`, `knowledge_sources`, `use_system_prompt: bool = True` (`docs/edge/ar/concepts/agents.mdx:779-811`). Creation paths are JSONC-first (`agents/<agent_name>.jsonc` + `crew.jsonc` inputs, `{placeholder}` interpolation, `crewai create crew <name>`), classic YAML (`config/agents.yaml` + `@CrewBase`, `crewai create crew <name> --classic`), and direct `Agent(role=..., goal=..., ...)` code (`docs/edge/ar/concepts/agents.mdx:812-954`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/concepts/`

## Guides, learn recipes, examples
`guides/` (26 en dirs incl. `advanced/`, `agents/`, `coding-tools/`, `concepts/`, `crews/`, `flows/`, `frontend/`, `migration/`, `tools/`) and `learn/` (35 en pages: `a2a-agent-delegation`, `kickoff-async`, `llm-selection-guide` (825 lines), `streaming-*`, `tool-hooks`, `human-in-the-loop`, `multimodal-agents`, …) plus `examples/` (`cookbooks.mdx` 50 lines, `example.mdx` 87 lines) are recipe-style `.mdx` (`03-docs.md:36041-49289`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/{guides,learn,examples}/`

## Tools catalog
`docs/edge/en/tools/` (86 pages, the largest subsection; 80 ar, 79 each ko/pt-BR) documents one tool per `.mdx` under `ai-ml/`, `integration/`, etc., e.g. `ai-ml/ragtool.mdx` (655 lines), `ai-ml/aimindtool.mdx`, `ai-ml/codeinterpretertool.mdx`, `ai-ml/dalletool.mdx` (`03-docs.md:54379-55014`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/tools/`

## MCP and observability
`mcp/` (7 pages × 4 locales: `dsl-integration`, `multiple-servers`, `overview` (725 lines en), `security`, `sse`, `stdio`, `streamable-http`) covers stdio/SSE/streamable-HTTP transports, auth, and tool filtering (`03-docs.md:49289-50697`). `observability/` (18 pages × 4 locales: `arize-phoenix`, `braintrust`, `datadog`, `galileo`, `langdb`, `langfuse`, `langtrace`, `maxim`, `mlflow`, `neatlogs`, `openlit`, `opik`, `overview`, `patronus-evaluation`, `portkey` (824 lines), `tracing`, `truefoundry`, `weave`) covers tracing backends (`03-docs.md:50697-53826`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/{mcp,observability}/`

## Changelog, locales, versioned snapshots
`changelog.mdx` exists once per locale (`docs/edge/en/changelog.mdx` 5327 lines; `docs/edge/ar/changelog.mdx` 2758 lines) as `<Update label="7 أكتوبر 2026">## v1.15.25 … ## ما الذي تغير / ### الميزات / ### إصلاحات الأخطاء / ## المساهمون @lorenzejay …` entries linking `https://github.com/crewAIInc/crewAI/releases/tag/1.15.25` (`docs/edge/ar/changelog.mdx:213-269`, `docs/edge/en/changelog.mdx:30258`).

The whole `edge/` tree is cloned per release into `docs/v1.10.0/` … `docs/v1.15.25/` (42 snapshots), each also carrying its own `enterprise-api.base.yaml` (571 lines) (`03-docs.md:156108-5048969`).

**Covers:** `docs/edge/{en,ar,ko,pt-BR}/changelog.mdx`, `docs/v1.10.0/` … `docs/v1.15.25/`

## Tracking scripts
`docs/common-room-tracking.js` (18 lines), verbatim core (`docs/common-room-tracking.js:7-27`):

```js
(function() {
  if (typeof window === 'undefined') return;
  if (typeof window.signals !== 'undefined') return;
  var script = document.createElement('script');
  script.src = 'https://cdn.cr-relay.com/v1/site/883520f4-c431-44be-80e7-e123a1ee7a2b/signals.js';
  script.async = true;
  ...
  document.head.appendChild(script);
})();
```

**Covers:** `docs/common-room-tracking.js`, `docs/reo-tracking.js`

## Truncation note
This chunk (`03-docs.md`, 5109460 lines) fully shows only short files (API stubs, tracking script, frontmatter). 4257 file blocks carry a `... (truncated, N more characters)` marker instead of full bodies, including `docs/edge/ar/changelog.mdx` (`03-docs.md:213`), `docs/edge/ar/concepts/agents.mdx` (`03-docs.md:739`), `checkpointing` (`03-docs.md:967`), `flows` (`03-docs.md:2738`), `knowledge` (`03-docs.md:3057`), `llms` (`03-docs.md:3495`), `memory` (`03-docs.md:3834`), `tasks` (`03-docs.md:5136`), `docs/edge/en/changelog.mdx` (`03-docs.md:30258`), and the `enterprise-api.base.yaml` body past `requestBody` (`03-docs.md:65900`). Claims above use only the visible excerpts; truncated bodies are not summarized.

**Covers:** `docs/` (31119 files: `docs/common-room-tracking.js`, `docs/reo-tracking.js`, `docs/index.mdx`, `docs/edge/`, `docs/v1.10.0/`–`docs/v1.15.25/`)
