[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Browser and Channels
**In one sentence:** This component gives Mastra agents a controllable browser (deterministic `AgentBrowser`, AI-driven `StagehandBrowser`, hosted `FirecrawlBrowser`, headless `BrowserViewer`) plus `DiscordProvider` and `SlackProvider` channel adapters that connect agents to chat platforms.
## Key points
- `AgentBrowser` (`browser/agent-browser/src/agent-browser.ts:1`) extends `MastraBrowser` with `id`, `name='AgentBrowser'`, `provider='vercel-labs/agent-browser'`, snapshot-plus-refs targeting, and `scope` defaulting to `'shared'` when `cdpUrl` is set else `'thread'` (`browser/agent-browser/src/agent-browser.ts:60`).
- `StagehandBrowser` (`browser/stagehand/src/stagehand-browser.ts:1`) extends `MastraBrowser` with `name='StagehandBrowser'`, `provider='browserbase/stagehand'`, natural-language `act/extract/observe` tools, and `env: 'LOCAL' | 'BROWSERBASE'` cloud selection (`browser/stagehand/src/types.ts:30`).
- `FirecrawlBrowser` (`browser/firecrawl/src/firecrawl-browser.ts:1`) subclasses `AgentBrowser`, provisions a remote sandbox per thread/shared session via `firecrawl.browser({ttl, activityTtl, streamWebView, profile, integration, origin})`, and never captures the remote PID (`browser/firecrawl/src/firecrawl-browser.ts:60`).
- `BrowserViewer` (`browser/browser-viewer/src/browser-viewer.ts:1`) launches Chrome via Playwright `chromium.launchServer`, exposes a per-thread CDP URL through `getCdpUrl(threadId)`, and targets CLI drivers (`cli: 'agent-browser' | 'browser-use' | 'browse' | 'browse-cli'`) (`browser/browser-viewer/src/types.ts:10`).
- All browser packages share the `shared` vs `thread` scope model implemented by per-provider `ThreadManager` subclasses that create, restore (`restoreBrowserState`), and destroy per-thread sessions (`browser/agent-browser/src/thread-manager.ts:40`).
- Remote-browser PID capture is explicitly skipped whenever the browser is reached over `cdpUrl` (agent-browser, stagehand, firecrawl), fixing a bug where `process.kill(-pid)` could signal an unrelated local process group (`browser/agent-browser/src/agent-browser.ts:190`).
- `DiscordProvider` (`channels/discord/src/discord-provider.ts:1`) implements `ChannelProvider` over `@chat-adapter/discord` with one-app-many-guilds installs, Ed25519-verified `POST /discord/events/:webhookId` route, `toolDisplay` default `'cards'`, and a provider-owned Gateway reconnect loop (`channels/discord/src/gateway-loop.ts:1`).
- `SlackProvider` (`channels/slack/src/provider.ts:1`) implements `ChannelProvider` over `@chat-adapter/slack` with manifest-based app creation, OAuth install flow, `verifySlackRequest` HMAC check, AES-256-GCM secret encryption, and `streaming: true` + `toolDisplay: 'grouped'` defaults (`channels/slack/src/provider.ts:50`).
---
## AgentBrowser (deterministic, refs-based)
Verbatim identity and lifecycle excerpts (`browser/agent-browser/src/agent-browser.ts`):
```ts
export class AgentBrowser extends MastraBrowser {
  override readonly name: string = 'AgentBrowser';
  override readonly provider: string = 'vercel-labs/agent-browser';
  // Default to 'shared' when cdpUrl is provided (connecting to existing browser)
  // Default to 'thread' otherwise (launching new browsers per thread)
  const effectiveScope = config.cdpUrl ? (config.scope ?? 'shared') : (config.scope ?? 'thread');
```
`ensureReady()` creates the thread session *before* `super.ensureReady()` in `thread` scope so `checkBrowserAlive()` has a browser to check; `doLaunch()` launches a shared `BrowserManager` only in `shared` scope and stores a never-launched placeholder in `thread` scope; `doClose()` awaits pending PID lookups, destroys all thread sessions, and closes the shared manager only in `shared` scope (`browser/agent-browser/src/agent-browser.ts:120`).

Extra config over the base (`browser/agent-browser/src/types.ts:10`):

| Parameter | Meaning |
|---|---|
| `cdpHeaders?: Record<string,string>` | Headers for `chromium.connectOverCDP` when using `cdpUrl` (e.g. Cloudflare bearer token) |
| `storageState?: string` | Playwright storage-state file (cookies/localStorage), lighter than `profile` |
| `recording?: BrowserRecordingOptions` | Opt-in; adds `browser_record` + `browser_record_caption` tools |
| `excludeTools?: BrowserToolName[]` | e.g. `['browser_screenshot']` for non-vision models |

PID helper (`browser/agent-browser/src/utils.ts:20`): `getBrowserPid(manager)` reads the browser-process PID via CDP `SystemInfo.getProcessInfo`, falling back from `manager.getBrowser()` to `context.browser()`, returning `undefined` when unavailable.

## AgentBrowser tools and schemas
Tool registry (`browser/agent-browser/src/tools/constants.ts:5`, `browser/agent-browser/src/tools/index.ts:30`): `createAgentBrowserTools(browser)` returns 16 tools — core `browser_goto/snapshot/click/type/press/select/scroll/close`, utility `browser_screenshot`, extended `hover/back/dialog/wait/tabs/drag`, escape-hatch `browser_evaluate`. Every tool wrapper does `browser.setCurrentThread(agent?.threadId); await browser.ensureReady(); return browser.<op>(input, threadId)` (`browser/agent-browser/src/tools/goto.ts:15`); `browser_close` closes only the thread session in non-shared scope and requires `agent.threadId` there (`browser/agent-browser/src/tools/close.ts:12`).

Key input schemas (`browser/agent-browser/src/schemas.ts:20`):

| Tool | Exact parameters |
|---|---|
| `goto` | `url`, `waitUntil?: 'load' \| 'domcontentloaded' \| 'networkidle'`, `timeout?` |
| `snapshot` | `interactiveOnly?`, `maxDepth?` |
| `click` | `ref`, `button?: 'left'\|'right'\|'middle'`, `clickCount?`, `modifiers?: ('Alt'\|'Control'\|'Meta'\|'Shift')[]`, `waitUntil?`, `timeout?` |
| `type` | `ref`, `text`, `clear?`, `delay?` |
| `press` | `key`, `modifiers?`, `waitUntil?`, `timeout?` |
| `select` | `ref`, `value? \| label? \| index?` (at least one required via `superRefine`) |
| `scroll` | `direction: 'up'\|'down'\|'left'\|'right'`, `amount?` (default 300), `ref?` |
| `dialog` | `triggerRef`, `action: 'accept'\|'dismiss'`, `text?` |
| `wait` | `ref?`, `state?: 'visible'\|'hidden'\|'attached'\|'detached'`, `timeout?` |
| `tabs` | `action: 'list'\|'new'\|'switch'\|'close'`, `index?` (required for `switch`), `url?` |
| `drag` | `sourceRef?/sourceSelector?`, `targetRef?/targetSelector?` (one source + one target required) |
| `evaluate` | `script` (bare expression, no `return`; async via IIFE), `arg?: unknown` |
| `screenshot` | `fullPage?`; `toModelOutput` maps `base64` to `image/png` media content |

`AgentBrowserThreadManager` (`browser/agent-browser/src/thread-manager.ts:40`): `scope 'shared'` reuses the shared manager; `scope 'thread'` launches a dedicated `BrowserManager` per thread with `headless/viewport/profile/executablePath/storageState/cdpUrl/cdpHeaders`, restores saved tab state (`restoreBrowserState` navigates first tab then opens the rest and `switchTo(activeTabIndex)`), and rolls back (untrack + close) on failure.

## StagehandBrowser (AI-driven, natural language)
Identity (`browser/stagehand/src/stagehand-browser.ts:30`): `name = 'StagehandBrowser'`, `provider = 'browserbase/stagehand'`, same `cdpUrl ? 'shared' : 'thread'` scope default. `buildStagehandOptions()` maps config to the `Stagehand` constructor: `env/model/experimental/disableAPI/selfHeal (default true)/domSettleTimeout/verbose/systemPrompt/logger/disablePino (default true)`, plus Browserbase `apiKey/projectId` or local `localBrowserLaunchOptions {cdpUrl, headless, viewport, userDataDir: profile, executablePath, preserveUserDataDir}` (`browser/stagehand/src/stagehand-browser.ts:90`). `setupCloseListener` tracks CDP `Target.targetCreated/targetDestroyed` page targets and never stores a PID for `env === 'BROWSERBASE'` or `cdpUrl != null` (`browser/stagehand/src/stagehand-browser.ts:200`).

Stagehand-specific config (`browser/stagehand/src/types.ts:40`):

| Parameter | Default / meaning |
|---|---|
| `env` | `'LOCAL'` \| `'BROWSERBASE'`, default `'LOCAL'` |
| `model?: ModelConfiguration` | default `'openai/gpt-4o'`; provider prefix must be one of `STAGEHAND_MODEL_PROVIDERS` (anthropic, azure, bedrock, cerebras, deepseek, gateway, google, groq, mistral, ollama, openai, perplexity, togetherai, vertex, xai) |
| `selfHeal?` | default `true` |
| `preserveUserDataDir?` | default `false`, only with `profile` |
| `recording?`, `excludeTools?` | same semantics as AgentBrowser |

Tool set (`browser/stagehand/src/tools/constants.ts:5`): `STAGEHAND_TOOLS = {ACT: 'stagehand_act', EXTRACT: 'stagehand_extract', OBSERVE: 'stagehand_observe', NAVIGATE: 'stagehand_navigate', TABS: 'stagehand_tabs', CLOSE: 'stagehand_close', SCREENSHOT: 'stagehand_screenshot'}` wired by `createStagehandTools` (`browser/stagehand/src/tools/index.ts:20`). Schemas (`browser/stagehand/src/schemas.ts:15`): `act {instruction, variables? (%name% substitution), useVision?, timeout?}`, `extract {instruction, schema? (JSON-schema record), timeout?}`, `observe {instruction?, onlyVisible?, timeout?}`, `navigate {url, waitUntil?}`, `tabs {action: list/new/switch/close, index?, url?}`, `screenshot {fullPage?}`, `close {}`. Utilities (`browser/stagehand/src/utils.ts:10`): `patchProfileExitType(profilePath)` rewrites `Default/Preferences` `profile.exit_type` from `Crashed` to `Normal`; `getStagehandChromePid(stagehand)` reads `(stagehand as any).state.chrome.process?.pid ?? chrome.pid` for `LOCAL` only.

## Firecrawl and BrowserViewer
`FirecrawlBrowser` (`browser/firecrawl/src/firecrawl-browser.ts:20`): requires `apiKey` or `FIRECRAWL_API_KEY`; injects `FirecrawlAgentBrowserThreadManager` via `createThreadManager`; `isRemoteThreadBrowser()` always returns `true`; shared-scope `doLaunch()` calls `firecrawl.browser(...)`, resolves the returned `cdpUrl` to WebSocket via `resolveCdpWebSocketUrl` (`browser/firecrawl/src/resolve-cdp.ts:5`, fetches `<http-cdp>/json/version` → `webSocketDebuggerUrl`, 10 s abort timeout), launches `BrowserManager` with `cdpUrl: wsUrl`, and deletes the sandbox (`deleteBrowser`) on failure/close. `FirecrawlAgentBrowserThreadManager.createSession` (`browser/firecrawl/src/firecrawl-thread-manager.ts:30`) does one `firecrawl.browser()` per thread and cleans up with `manager.close()` + `deleteBrowser(id)`. Session options (`browser/firecrawl/src/types.ts:15`): `ttl?`, `activityTtl?`, `streamWebView?`, `profile?: {name, saveChanges?}` (Firecrawl named sandbox profile, distinct from local `AgentBrowserConfig.profile`), `integration?`, `origin?`.

`BrowserViewer` (`browser/browser-viewer/src/browser-viewer.ts:40`): `name = 'BrowserViewer'`, `provider = 'browser-viewer'`, `providerType = 'cli'`, `cli: CLIProvider`; `doLaunch()` connects to existing CDP or `createSharedSession()`; thread scope launches lazily in `ensureReady()`; `getCdpUrl(threadId)` delegates to the thread manager; `connectToExternalCdp(cdpUrl, threadId)` attaches Playwright for screencast without launching. `BrowserViewerThreadManager` (`browser/browser-viewer/src/thread-manager.ts:40`) launches per-thread Chrome via `chromium.launchServer({headless, args: ['--remote-debugging-port=<cdpPort>', '--no-first-run', '--no-default-browser-check'], executablePath?})`, discovers the CDP URL from the `DevToolsActivePort` file, creates context + page + CDP session, and watches `browserServer 'close'`, `browser 'disconnected'`, and browser-level `Target.setDiscoverTargets`/`Target.targetDestroyed` for disconnects; cleanup detaches CDP, closes browser + server, and fires `onBrowserClosed`.

## Discord channel
`resolveDiscordAdapterConfig` (`channels/discord/src/discord-provider.ts:30`) defaults `streaming: true`, `typingStatus: true`, `toolDisplay: 'cards'`, `gateway: true`, while the adapter entry handed to core carries `gateway: false` so only the provider loop runs. `DiscordProvider` (`channels/discord/src/discord-provider.ts:80`) keeps `#adapters` and `#gatewayLoops` (one abortable loop per installation), a guild-keyed `DiscordInstallStore`, and an app config stored once. `getRoutes()` mounts `POST /discord/events/:webhookId` with `requiresAuth: false`, delegating raw bytes to `adapter.handleWebhook` (Ed25519 verification breaks if the body is re-serialized). `connect()` returns the `oauth` variant (invite URL) since Discord has no programmatic app creation; guilds confirm eagerly (bot already member) or lazily from the first interaction's `guild_id` (`activateGuild`).
- Commands (`channels/discord/src/commands.ts:10`): `DEFAULT_COMMANDS = [{name: 'help', description: 'Show what this bot can do'}]`; `normalizeCommands` lowercases, strips leading `/`, keeps `[a-z0-9_-]`, clamps name 1–32 / description 1–100, drops empties/duplicates; `hashCommands` order-independent sha256 (16 hex chars) skips re-`PUT` (Discord allows 200 creates/day/guild).
- Gateway loop (`channels/discord/src/gateway-loop.ts:40`): `GATEWAY_SESSION_MS = 24h`, `HEALTHY_SESSION_MS = 60s`, `INITIAL_BACKOFF_MS = 5s`, `MAX_BACKOFF_MS = 15min`, `RECONNECT_DELAY_MS = 1s`; sessions ending before healthy threshold back off exponentially; REST `GET /applications/@me` distinguishes revoked (`invalid` → park) from transient (`unreachable` → keep backing off).
- Reconcile (`channels/discord/src/reconcile.ts:10`): `SNAPSHOT_TTL_MS = 30min`; `planReconcile` activates a pending install only on exactly one new uncontested guild, honoring `targetGuildId` and never claiming owned guilds.
- Crypto (`channels/discord/src/crypto.ts:10`): opt-in AES-256-GCM + HKDF-SHA256, format `aes-256-gcm-hkdf:base64(salt):base64(iv):base64(authTag):base64(ciphertext)`; `decrypt` no-ops on plaintext. REST constants (`channels/discord/src/types.ts:10`): `DISCORD_API_BASE_URL = 'https://discord.com/api/v10'`, `DEFAULT_INVITE_SCOPES = ['bot', 'applications.commands']`, `DEFAULT_INVITE_PERMISSIONS` = view/send/threads/embeds/files/history/reactions/use-commands bitfield.

## Slack channel
`resolveSlackAdapterConfig` (`channels/slack/src/provider.ts:40`) merges deprecated `adapterConfig` with top-level fields, defaults `streaming: true`, and picks `toolDisplay` `'grouped'` when streaming else `'cards'`. `SlackProvider` (`channels/slack/src/provider.ts:100`) supports construction with `refreshToken`/`tokenResolver`, runtime `configure({refreshToken, token?} | null)`, `__attach(mastra)` re-registration, AES-256-GCM install/pending/config-token encryption keyed by `encryptionKey ?? MASTRA_ENCRYPTION_KEY`, and `stripTrailingSlash` URL normalization. `hashConfig` sha256-16 detects app renames/description/slash-command/baseUrl changes.
- Manifest client (`channels/slack/src/client.ts:1`): programmatic app creation/rotation via the Slack manifest API. Manifest defaults (`channels/slack/src/manifest.ts:1` via `channels/slack/src/index.ts:50`): `DEFAULT_BOT_SCOPES`, `DEFAULT_BOT_EVENTS` re-exported from the package index.
- Crypto (`channels/slack/src/crypto.ts:5`): `verifySlackRequest({signingSecret, timestamp, body, signature})` rejects replays outside ±300 s and compares `v0=HMAC-SHA256('v0:ts:body')` with `timingSafeEqual`; `parseSlackFormBody` via `URLSearchParams`; `encrypt/decrypt` AES-256-GCM/HKDF format `aes-256-gcm-hkdf:<salt>:<iv>:<authTag>:<ciphertext>`.
- Adapter config (`channels/slack/src/types.ts:20`): `SlackAdapterStreamingConfig` (`streaming` on; `toolDisplay: 'cards'|'text'|'timeline'|'grouped' (default)|'hidden'|fn`) vs `SlackAdapterStaticConfig` (`streaming: false`; only static `toolDisplay`); shared `textFormat?: 'markdown' (default)|'plain'`, `typingStatus?: true (defaults "is typing…/is calling {tool}/is waiting for approval…")|false|fn`.
- Schemas (`channels/slack/src/schemas.ts:1`): `SlackInstallationDataSchema`, `SlackPendingDataSchema`, `SlackConfigDataSchema`; slash commands normalize `string → {command, description: 'Run <cmd>', prompt: '{{text}}'}` (`channels/slack/src/provider.ts:150`).

## Tests and coverage notes
- Shared lifecycle factory (`browser/_test-utils/src/factory.ts:75`): `BrowserTestConfig {scope: 'shared'|'thread', profile: boolean, headless: boolean}`, `ALL_CONFIGS` (8 scope×profile×headless combos), `getActiveConfigs()` (headed only with `BROWSER_TEST_HEADED=1`), `createProviderTests(factory)` (programmatic-close and manual-kill tests asserting process exit, lock-file removal, and `exit_type → Normal` when `patchesExitType`), `createHeadlessSwitchingTests(factory)`.
- Provider suites in-chunk: `agent-browser.test.ts` (782 lines, mocked `BrowserManager`), `close/dialog/drag/errors/evaluate/integration/pid-cleanup/profile-lifecycle/tabs/thread-manager/types/wait` tests; `stagehand-browser.test.ts` (909 lines), `thread-manager`, `utils`, `pid-cleanup`, `profile-lifecycle` tests; `browser-viewer.test.ts` (62 lines); Discord `discord-provider` (1562 lines), `gateway-loop`, `reconcile`, `gateway` tests; Slack `client`, `crypto`, `manifest`, `provider`, `schemas` tests.
- Truncated in the chunk digest (only partial excerpts visible, do not infer beyond them): `browser/_test-utils/CHANGELOG.md`, `browser/_test-utils/src/factory.ts` (tail), `browser/agent-browser/CHANGELOG.md`, `browser/agent-browser/src/__tests__/agent-browser.test.ts`, `browser/agent-browser/src/agent-browser.ts` (1721 lines), `browser/browser-viewer/src/browser-viewer.ts` (416 lines), `browser/browser-viewer/src/thread-manager.ts` (707 lines), `browser/stagehand/CHANGELOG.md`, `browser/stagehand/src/__tests__/stagehand-browser.test.ts` (909 lines), `browser/stagehand/src/stagehand-browser.ts` (1398 lines), `browser/stagehand/src/thread-manager.ts` (182 lines), `channels/discord/CHANGELOG.md`, `channels/discord/src/discord-client.ts` (322 lines), `channels/discord/src/discord-provider.ts` (1144 lines), `channels/discord/src/discord-provider.test.ts` (1562 lines), `channels/discord/src/install-store.ts` (223 lines), `channels/discord/src/types.ts` (331 lines, tail), `channels/slack/CHANGELOG.md`, `channels/slack/src/client.ts` (334 lines), `channels/slack/src/provider.ts` (1785 lines), `channels/slack/src/types.ts` (596 lines, tail).

**Covers:** `browser/_test-utils`, `browser/agent-browser`, `browser/browser-viewer`, `browser/firecrawl`, `browser/stagehand`, `channels/discord`, `channels/slack`
