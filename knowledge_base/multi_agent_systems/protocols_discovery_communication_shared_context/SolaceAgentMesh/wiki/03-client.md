> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# client
**In one sentence:** The `client` component is the entire user-facing interaction layer of Solace Agent Mesh, comprising the Python `sam-rest-client` SDK/CLI for submitting tasks to the REST Gateway and the React `webui/frontend` chat application for conversing with agents.
## Key points
- The Python SDK exposes `SAMRestClient.invoke(agent_name, prompt, files, mode, timeout_seconds, polling_interval_seconds)` with `mode='async'` (v2 polling, default) or `mode='sync'` (legacy v1 blocking) (`client/sam-rest-client/src/sam_rest_client/client.py:146-174`).
- Async tasks are submitted with `POST /api/v2/tasks` expecting HTTP `202` with a `taskId`, then polled at `GET /api/v2/tasks/{task_id}` until HTTP `200`, raising `SAMTaskTimeoutError` on `asyncio.TimeoutError` and `SAMTaskFailedError` carrying `error_details` when the task reports an error (`client/sam-rest-client/src/sam_rest_client/client.py:204-253`).
- Results are wrapped in `SAMResult` (`get_text()`, `get_artifacts()`, `is_success()`, `raw_result`) and per-artifact `SAMArtifact` helpers (`get_content(version)`, `save_to_disk(path)`) that download via `GET /api/v2/artifacts/{name}` or `/versions/{version}` with a `session_id` query param (`client/sam-rest-client/src/sam_rest_client/client.py:49-121`).
- The `sam-rest-cli` entry point (`sam-rest-cli = "sam_rest_client.cli:main"`) takes `--url` (required), `--agent` (required), `--prompt` (required), repeatable `--file`, `--mode` (`async`/`sync`, default `async`), `--timeout` (default `120`), `--token` (default `$SAM_AUTH_TOKEN`), and `--log` (`client/sam-rest-client/src/sam_rest_client/cli.py:40-73`; `client/sam-rest-client/pyproject.toml:30`).
- The frontend is a React 19 + TanStack Query v5 + Tailwind v4 + Radix UI app (`@/` maps to `src/`) whose `App` nests `QueryProvider > ThemeProvider > CsrfProvider > FeatureFlagProvider > ConfigProvider > ChatSurfaceProvider > AuthProvider > SSEProvider > ProjectProvider > AudioSettingsProvider > TaskProvider > TextSelectionProvider` (`client/webui/frontend/.claude/CLAUDE.md:5-8`; `client/webui/frontend/src/App.tsx:4-37`).
- Every frontend API resource lives in `src/lib/api/<resource>/` as `service.ts` + `keys.ts` + `hooks.ts` + `index.ts`, calling the centralized `api.webui.*` / `api.platform.*` client with hierarchical `as const` TanStack Query keys and `useQuery`/`useMutation` hooks (`client/webui/frontend/.claude/docs/api-endpoints.md:3-44`).
- Feature flags flow `features.yaml → GET /api/v1/config/features → FeatureFlagProvider/SamFeatureProvider → useBooleanFlagValue/useBooleanFlagDetails → useIs<Feature>Enabled` wrappers in `src/lib/hooks/feature-flags/`, never called directly from components (`client/webui/frontend/.claude/docs/feature-flags.md:4-12`).
- Testing is split between Vitest `unit` (jsdom, `*.test.tsx` co-located, MSW mocks, `StoryProvider`/mock providers) and `storybook` (Playwright browser, `*.stories.tsx` `play` functions) projects, plus Cypress e2e tagged `@community` (`client/webui/frontend/.claude/docs/testing.md:5-36`; `client/webui/frontend/cypress/README.md:62-121`).
---
## sam-rest-client — package and public surface
Installable SDK for the SAM REST API Gateway (`client/sam-rest-client/README.md:9-13`; `client/sam-rest-client/pyproject.toml:6-19`).

```toml
name = "sam-rest-client"
version = "0.1.0"
requires-python = ">=3.9"
dependencies = ["httpx[http2]==0.28.1", "pydantic==2.11.9", "rich==14.1.0"]
```

Public exports (`client/sam-rest-client/src/sam_rest_client/__init__.py:5-16`):

```python
from .client import (
    SAMRestClient,
    SAMResult,
    SAMArtifact,
    SAMTaskTimeoutError,
    SAMTaskFailedError,
    SAMClientError,
)
```

Canonical usage (`client/sam-rest-client/README.md:31-79`):

```python
client = SAMRestClient(
    base_url="http://localhost:8080",
    auth_token="your-bearer-token-here",
)
final_result = await client.invoke(
    agent_name="OrchestratorAgent",
    prompt="Summarize the attached sales data.",
    files=[("sales.csv", open("sales.csv", "rb"))],
    timeout_seconds=120,
)
print(final_result.get_text())
artifacts = final_result.get_artifacts()
await client.close()
```

Legacy v1 call (`client/sam-rest-client/README.md:98-106`):

```python
legacy_result = await client.invoke(
    agent_name="LegacyAgent",
    prompt="A quick task.",
    mode='sync'
)
```

## sam-rest-client — client.py invocation and errors
Constructor and `invoke` dispatcher (`client/sam-rest-client/src/sam_rest_client/client.py:134-174`):

```python
def __init__(self, base_url: str, auth_token: Optional[str] = None, log_file_handle: Optional[IO] = None):
    self.base_url = base_url.rstrip('/')
    headers = {}
    if auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"
    self._client = httpx.AsyncClient(headers=headers, timeout=30.0)

async def invoke(
    self,
    agent_name: str,
    prompt: str,
    files: Optional[List[Tuple[str, IO]]] = None,
    mode: Literal['async', 'sync'] = 'async',
    timeout_seconds: int = 120,
    polling_interval_seconds: int = 2,
) -> SAMResult:
    if mode == 'sync':
        return await self._invoke_sync(agent_name, prompt, files)
    elif mode == 'async':
        return await self._invoke_async(agent_name, prompt, files, timeout_seconds, polling_interval_seconds)
```

Sync path posts multipart `{"agent_name", "prompt"}` + `files` to `/api/v1/invoke` and raises `SAMTaskFailedError(task_data.error.message, ...)` when `task_data.error` is set (`client/sam-rest-client/src/sam_rest_client/client.py:176-202`). Async path posts to `/api/v2/tasks`, requires `202`, parses `TaskIdResponse.taskId`, polls `GET /api/v2/tasks/{task_id}` returning on `200`, raising `SAMClientError` on any non-`202` poll status and `SAMTaskTimeoutError(f"Task {task_id} did not complete within {timeout} seconds.")` on timeout (`client/sam-rest-client/src/sam_rest_client/client.py:204-253`). Artifact download validates the relative URL and appends params (`client/sam-rest-client/src/sam_rest_client/client.py:256-266):

```python
async def _download_artifact(self, relative_url: str, params: Dict[str, Any]) -> bytes:
    if not relative_url.startswith('/'):
        raise ValueError("Artifact URL must be a relative path starting with '/'")
    download_url = f"{self.base_url}{relative_url}"
```

| Exception | Raised when (`client/sam-rest-client/src/sam_rest_client/client.py:9-22`) |
|---|---|
| `SAMClientError` | Base error; HTTP submit/poll failures; artifact with no name |
| `SAMTaskTimeoutError(SAMClientError)` | `asyncio.TimeoutError` during polling |
| `SAMTaskFailedError(SAMClientError)` | Task payload carries `error`; exposes `.error_details` |

Pydantic shapes (`client/sam-rest-client/src/sam_rest_client/client.py:24-47`): `TaskIdResponse{taskId}`, `ArtifactInfo{name, mimeType→mime_type, size, version, created, metadata}`, `A2AError{code, message, data}`, `TaskResult{id, sessionId, status, artifacts, result, error}`.

## sam-rest-client — cli.py
`sam-rest-cli -h`; example `sam-rest-cli --url http://localhost:8080 --agent OrchestratorAgent --prompt "..."` (`client/sam-rest-client/README.md:81-92`). Flags (`client/sam-rest-client/src/sam_rest_client/cli.py:40-73`):

| Flag | Required / default | Meaning |
|---|---|---|
| `--url` | required | Gateway base URL, e.g. `http://localhost:8080` |
| `--agent` | required | Target agent name |
| `--prompt` | required | Prompt text |
| `--file` | repeatable (`action="append"`) | File to upload, e.g. `--file /path/to/file1.txt` |
| `--token` | default `$SAM_AUTH_TOKEN` | Bearer token |
| `--mode` | `async`/`sync`, default `async` | v2 polling vs v1 blocking |
| `--timeout` | `int`, default `120` | Async completion timeout (s) |
| `--log` | optional path | Raw server responses for debugging |

Runtime behavior: opens `--log` for writing (exit `1` on `IOError`), builds `SAMRestClient(base_url=args.url, auth_token=args.token, log_file_handle=...)`, verifies each `--file` exists, shows a Rich spinner while `await client.invoke(...)`, prints the text in a `Panel`, lists artifacts as `1. {name} ({mime_type}, {size} bytes)`, asks `Download artifacts to the current directory? (y/n)`, and always closes file handles, `await client.close()`, and the log handle (`client/sam-rest-client/src/sam_rest_client/cli.py:75-171`). `main()` runs `asyncio.run(main_async())` and exits `0` on `KeyboardInterrupt` (`client/sam-rest-client/src/sam_rest_client/cli.py:176-183`).

## webui/frontend — positioning and shell
React chat UI for SAM: real-time chat with artifact preview sidepanel and agent-flow visualization, agent discovery cards, enterprise-only Activities page, file upload/artifact preview/download, live updates over SSE (`client/webui/frontend/README.md:7-23`). Requires Node `>=25.5.0 <26`, `npm ci` in `client/webui/frontend`, `npm run dev` / `npm run lint` (`client/webui/frontend/README.md:25-54`; `client/webui/frontend/package.json:40`). Published as `@SolaceLabs/solace-agent-mesh-ui` `2.13.4` with `dist/index.js` + `dist/solace-agent-mesh-ui.css` (`client/webui/frontend/package.json:28-48`).

Module layout under `src/lib/` (`client/webui/frontend/README.md:46-54`): `/components` (chat, UI, page layouts), `/hooks`, `/types`, `/contexts`, `/providers`, `/utils`. Key components `ChatPage`, `ChatMessageList`, `ChatInputArea`, `FlowChartPanel`; agent cards/graph on the discovery page; backend via SSE + REST (`client/webui/frontend/README.md:57-83`).

App bootstrap (`client/webui/frontend/src/main.tsx:1-11`; `client/webui/frontend/src/App.tsx:4-37`):

```tsx
createRoot(document.getElementById("root")!).render(
    <StrictMode><App /></StrictMode>
);
```

Hash router (`client/webui/frontend/src/router.tsx:1-40`): `createHashRouter` with public `/share/:shareId` outside `AppLayout`, `/ → /chat` redirect, `chat`, `agent-mode/chat`, `agent-mode/recent-chats`, `recent-chats`, `shared-chat/:shareId`, `projects` (+ `:id` loader), `artifacts`, plus workflow/model/shared-session pages. Auth callback entry `auth-callback.html → /src/auth/authCallbackLoader.tsx` (`client/webui/frontend/auth-callback.html:1-14`).

Build/config: Vite `outDir: "static"`, entries `index.html` + `auth-callback.html`, `@ → ./src` alias, backend proxy targets from `VITE_BACKEND_PORT`/`FASTAPI_PORT` (default `8000`) and `VITE_PLATFORM_PORT` (default `8001`), plus a `generateVersionMetadata` plugin writing `static/ui-version.json` (`client/webui/frontend/vite.config.ts:40-60`); library build via `vite.lib.config.ts` (`build-lib`, `build-types`, `build-package` scripts in `client/webui/frontend/package.json:44-48`); shadcn `style: "new-york"`, `baseColor: "neutral"`, aliases `@/components`, `@/lib/utils`, `@/lib/components/ui` (`client/webui/frontend/components.json:3-21`); Prettier `tabWidth: 4`, `printWidth: 250`, `arrowParens: "avoid"`, `tailwindcss` plugin (`client/webui/frontend/.prettierrc:1-8`).

## webui/frontend — src/lib/api layer
Centralized token-aware client (`client/webui/frontend/src/lib/api/client.ts:1-67`): `RequestOptions{headers, signal, keepalive, credentials}`; generic `get/post/put/delete/patch` with `{ fullResponse: true }` overload returning raw `Response`; tokens in `localStorage` (`access_token`, `sam_access_token`, `refresh_token`); shared `pendingRefresh` promise deduplicating concurrent 401 refreshes; proactive refresh `PROACTIVE_REFRESH_MARGIN_MS = 5 * 60 * 1000`. Barrel re-exports `client` plus `artifacts, features, people, projects, sessions, models, research, scheduled-tasks, share` (`client/webui/frontend/src/lib/api/index.ts:1-9`).

Per-resource convention, four files (`client/webui/frontend/.claude/docs/api-endpoints.md:3-21`):

```text
src/lib/api/<resource>/
├── service.ts   # Raw API calls
├── keys.ts      # TanStack Query cache keys
├── hooks.ts     # React hooks (queries + mutations)
└── index.ts     # Barrel re-export
```

Services call `api.webui.*` (WebUI backend) or `api.platform.*` (Platform API), e.g. `api.webui.get<{ projects: Project[]; total: number }>("/api/v1/projects?include_artifact_count=true")` (`client/webui/frontend/.claude/docs/api-endpoints.md:15-44`). Keys are hierarchical `as const` factories (`all → lists/details → detail(id) → artifacts(id)`); queries use `useQuery` with `refetchOnMount: "always"` and `skipToken` for nullable IDs; mutations invalidate keys (`invalidateQueries`) or `removeQueries` for deletes (`client/webui/frontend/.claude/docs/api-endpoints.md:44-84`). Example model hooks `useModelById/useModelConfigs/useDeleteModel` invalidating `modelKeys.lists()` + `modelKeys.status()` (`client/webui/frontend/src/lib/api/models/hooks.ts:18-55`).

Artifacts module handles session- vs project-scoped content: `isProjectArtifact` matches `sessionId` starting `project:`/`project-` or `source === "project"`; project artifacts use `/api/v1/artifacts/null/{filename}?project_id=...`, session artifacts `/api/v1/artifacts/{sessionId}/{filename}`; `getArtifactContentWithValidation({sessionId?, projectId?, filename, version?})` defaults `version` to `"latest"`; `fetchPdfBlob(url)` converts `data:` URLs to blob URLs because PDF.js cannot handle them, otherwise fetches with bearer/cookie auth (`client/webui/frontend/src/lib/api/artifacts/service.ts:9-55`).

## webui/frontend — components, hooks, providers, state
API submodules in chunk: `artifacts, features, models, people, projects, research, scheduled-tasks, sessions, share`, each with `service/keys/hooks(/types)` files. Component families: `activities, agents, chat, common, header, layout, models, navigation, pages, projects, prompts, research, scheduled-tasks, settings, share, toast, ui, utils, web, workflowVisualization, workflows`, plus `jsonViewer`. Representative hooks: `useAgentCards, useAgentSelection, useArtifactOperations, useArtifactPreview, useArtifacts, useAudioSettings, useAuthContext, useChatContext, useChatSurface, useConfigContext, useCsrfContext, useDownload, useDragAndDrop, useIndexingSSE, useNotificationSSE, useCollaborativeSession, useMoveSession, useLocalStorage, useNavigationItems`. Providers: `AudioSettings, Auth, Chat, ChatSurface, Config, Csrf, FeatureFlag, Project, Query, SSE, SharedChat, Task, Theme` (plus `QueryClient`, `openfeature`, `themes`).

Theming/styling rules (`.claude/CLAUDE.md:9-21`): CSS-variable palette only (e.g. `--primary-text-wMain`), never `currentTheme === "dark"` branches, never hardcode hex, `darkSurface` for guaranteed-dark surfaces; standard `Button/Input/Select` primitives, `cn()` merging, Tailwind v4 `(--var)` syntax; UUIDs via `uuidv4({})` from `uuid`, never `crypto.randomUUID()` (breaks over plain HTTP).

## webui/frontend — feature flags and testing
Flag entries (`features.yaml` in the Python root) carry `key, name, release_phase, default, jira` + optional `description`, overridable via `SAM_FEATURE_<UPPER_KEY>`; fetched once at startup (`staleTime: Infinity`, default `false` on failure) (`client/webui/frontend/.claude/docs/feature-flags.md:23-24`). Wrapper hooks live in `src/lib/hooks/feature-flags/` (`useIsMentionsEnabled, useIsProjectSharingEnabled, useIsProjectIndexingEnabled, useIsAutoTitleGenerationEnabled, useIsChatSharingEnabled, useIsInlineActivityTimelineEnabled`), each JSDoc-tagged with feature/flag-key/Jira epic; compound flags add runtime conditions, e.g. mentions requires `identityServiceType !== null` (`client/webui/frontend/.claude/docs/feature-flags.md:27-80`). `useConfigContext().configFeatureEnablement` is deprecated (`client/webui/frontend/.claude/docs/feature-flags.md:114-116`).

Test commands (`client/webui/frontend/.claude/docs/testing.md:11-16`): `test:unit`, `test:storybook`, `ci:storybook:coverage`; unit tests for logic/state with MSW mocks, story `play` functions for visual/interaction variants. Conventions: `expect.extend(matchers)` for jest-dom assertions; `StoryProvider` + `MockAuth/Chat/Config/Project/Task` providers; setup `.storybook/vitest.globals.ts` (localStorage mock, `Promise.withResolvers` polyfill) then `.storybook/vitest.setup.ts` (`matchMedia`, `ResizeObserver`); fixtures in `src/stories/mocks/` (`client/webui/frontend/.claude/docs/testing.md:47-100`).

Cypress (`client/webui/frontend/cypress/README.md:7-16,109-121`): `e2e/{chat-page,agents-page}.cy.ts` (+ `projects`, `workflows-page`), `support/{e2e,commands,simple-session-commands,workflow-commands,cleanup-commands}.ts`; base URL `http://localhost:3000` (override `CYPRESS_BASE_URL`); 1280x720, 2 run-mode retries, video+screenshots, JUnit reporter; custom commands `navigateToChat/navigateToAgents/startNewChat/ensureSamSession/waitForWorkflowToLoad`. Agents-page spec searches `agentSearchInput` for `Orch` (expects `Click for details`) and `ImposterAgent` (expects no match + `Clear Filter` reset) (`client/webui/frontend/cypress/e2e/agents-page.cy.ts:1-18`).

No truncation notice was found in the chunk; headers enumerate 823 source files, all under `client/sam-rest-client/` (5) and `client/webui/frontend/` (818).

**Covers:** `client/sam-rest-client/README.md`, `client/sam-rest-client/pyproject.toml`, `client/sam-rest-client/src/sam_rest_client/__init__.py`, `client/sam-rest-client/src/sam_rest_client/client.py`, `client/sam-rest-client/src/sam_rest_client/cli.py`, `client/webui/frontend/README.md`, `client/webui/frontend/package.json`, `client/webui/frontend/vite.config.ts`, `client/webui/frontend/vite.lib.config.ts`, `client/webui/frontend/components.json`, `client/webui/frontend/src/App.tsx`, `client/webui/frontend/src/AppLayout.tsx`, `client/webui/frontend/src/router.tsx`, `client/webui/frontend/src/main.tsx`, `client/webui/frontend/src/lib/api/`, `client/webui/frontend/src/lib/components/`, `client/webui/frontend/src/lib/hooks/`, `client/webui/frontend/src/lib/providers/`, `client/webui/frontend/src/lib/contexts/`, `client/webui/frontend/.claude/`, `client/webui/frontend/.storybook/`, `client/webui/frontend/cypress/`
