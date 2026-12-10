[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs-website
**In one sentence:** docs-website is the Docusaurus 3 site that builds, versions, and deploys the Haystack documentation at `https://docs.haystack.deepset.ai` from narrative `docs/` plus auto-generated `reference/`.
## Key points
- Publishes a Docusaurus 3 site to `https://docs.haystack.deepset.ai` with guides, tutorials, and API references plus multi-version support (docs-website/README.md:3, docs-website/README.md:24).
- Runs two `plugin-content-docs` instances simultaneously: `docs/` at `/docs/` and `reference/` at `/reference/`, each with its own sidebar and versions files (docs-website/README.md:99).
- Caps built versions with `MAX_TOTAL_VERSIONS = 6` (`current` + unstable + most recent stable) and labels `current` as `3.4-unstable` at path `next` with `lastVersion: '3.3'` (docs-website/docusaurus.config.js:13, docs-website/docusaurus.config.js:93).
- Requires narrative edits in `docs/` for `main` and in both `docs/` and `versioned_docs/version-<highest>/` for stable fixes, while `reference/` is auto-generated from Python docstrings and must not be hand-edited (docs-website/CONTRIBUTING.md:77, docs-website/CONTRIBUTING.md:220).
- Exposes server endpoints `api/mcp.ts` (`/api/mcp` proxy with `MCP_WORKSPACE_ID`/`SEARCH_API_TOKEN`), `api/search.ts` (`query`/`filter` over `SEARCH_API_WORKSPACE`/`SEARCH_API_DEPLOYMENT`/`SEARCH_API_TOKEN`), and `api/well-known.ts` JSON 404 for OAuth probes (docs-website/api/mcp.ts:1, docs-website/api/search.ts:11, docs-website/api/well-known.ts:1).
- Rewrites cross-instance links with `src/remark/versionedReferenceLinks.js` (`/reference/slug -> /reference/{version}/slug`, `/docs/slug -> /docs/{version}/slug`) and enforces `onBrokenLinks: 'throw'`, `onBrokenAnchors: 'throw'`, `onDuplicateRoutes: 'throw'` (docs-website/src/remark/versionedReferenceLinks.js:1, docs-website/docusaurus.config.js:33).
- Generates `llms.txt` via `docusaurus-plugin-generate-llms-txt` (`outputFile: 'llms.txt'`) plus `plugins/txtLoaderPlugin.js` Webpack `asset/source` rule for `\.txt$`, and tests Python snippets with `scripts/test_python_snippets.py` markers `<!-- test-ignore -->` / `<!-- test-run -->` / `<!-- test-concept -->` (docs-website/docusaurus.config.js:155, docs-website/scripts/test_python_snippets.py:11).
---
## Site shell and configuration
Docusaurus config, Node wiring, hosting rewrites/redirects, and version manifests.

`docusaurus.config.js` sets site identity and strict builds:

```js
url: 'https://docs.haystack.deepset.ai',
baseUrl: '/',
onBrokenLinks: 'throw',
onBrokenAnchors: 'throw',
onDuplicateRoutes: 'throw',
```

Version windowing (docs-website/docusaurus.config.js:13):

```js
const MAX_TOTAL_VERSIONS = 6;
const unstableVersions = versions.filter(v => v.endsWith('-unstable'));
const activeVersions = [
  'current',
  ...unstableVersions,
  ...versions.filter(v => !v.endsWith('-unstable')),
].slice(0, MAX_TOTAL_VERSIONS);
```

Dual docs plugin instances share the remark plugin (docs-website/docusaurus.config.js:82, docs-website/docusaurus.config.js:131):

```js
// classic preset docs instance
sidebarPath: './sidebars.js',
exclude: ['**/_templates/**'],
beforeDefaultRemarkPlugins: [require('./src/remark/versionedReferenceLinks')],
versions: { current: { label: '3.4-unstable', path: 'next', banner: 'unreleased' } },
lastVersion: '3.3',
// second instance
id: 'reference',
path: 'reference',
routeBasePath: 'reference',
sidebarPath: './reference-sidebars.js',
```

`package.json` scripts and stack (docs-website/package.json:5, docs-website/README.md:90):

| Technology | Version | Purpose |
|------------|---------|---------|
| Docusaurus | 3.8.1 (README) / 3.10.2 (package.json) | Static site generator |
| React | 19.0.0 | UI framework |
| MDX | 3.0.0 | Markdown with JSX |
| Node.js | ≥18.0 | Runtime environment |

| Command | Description |
|---------|-------------|
| `npm install` | Install all dependencies |
| `npm start` | Start dev server with live reload (http://localhost:3000) |
| `npm run build` | Build production static files to `build/` |
| `npm run serve` | Preview production build locally |
| `npm run clear` | Clear Docusaurus cache |
| `npm run docusaurus` | Run Docusaurus CLI directly |
| `npm run swizzle` | Eject/customize theme components |
| `npm run generate-llms-txt` | Regenerate `llms.txt` |

`vercel.json` rewrites `/.well-known/:path*` to `/api/well-known` and redirects legacy routes, e.g. `/docs/api/:path*` to `/reference/`, `/v:ver/docs/:slug*` to `/docs/:slug*`, `/docs/next/:slug*` to `/docs/:slug*`, plus renames like `/reference/agent-api` to `/reference/agents-api` (docs-website/vercel.json:2, docs-website/vercel.json:5).

Project layout from `README.md` (docs-website/README.md:60):

```
docs-website/
├── docs/                          # Main documentation (guides, tutorials, concepts)
│   ├── _templates/               # Authoring templates (excluded from build)
│   ├── concepts/                 # Core Haystack concepts
│   ├── pipeline-components/      # Component documentation
├── reference/                     # API reference (auto-generated, do not edit manually)
├── versioned_docs/               # Versioned copies of docs/
├── reference_versioned_docs/     # Versioned copies of reference/
├── src/                          # React components and custom code
├── static/                       # Static assets (images, files)
├── scripts/                      # Build and test scripts
├── sidebars.js                   # Navigation for docs/
├── reference-sidebars.js         # Navigation for reference/
├── docusaurus.config.js          # Main Docusaurus configuration
├── versions.json                 # Available docs versions
├── reference_versions.json       # Available API reference versions
└── package.json                  # Node.js dependencies and scripts
```

## Authoring workflow
`AGENTS.md` keeps `docs-website` API names, import paths, and links current, omits explicit `.warm_up()` unless required, and treats `docs-website/docs/` as authoritative navigable source with `sidebars.js` updates (docs-website/AGENTS.md:5, docs-website/AGENTS.md:7). `docs/AGENTS.md` adds component-page rules: `## Overview` near top, document outputs/extractor side effects/exact `doc.meta` keys, use `ChatPromptBuilder`/`ChatMessage`/chat generators and `result["last_message"]` (docs-website/docs/AGENTS.md:4).

`CONTRIBUTING.md` quickstart (docs-website/CONTRIBUTING.md:21):

```bash
npm install
npm start
```

```bash
npm run build && npm run serve
```

Where to edit (docs-website/CONTRIBUTING.md:77):

| Your change | Edit here | Also edit here |
|---|---|---|
| New feature on Haystack `main` | `docs/` | — |
| Fix in current stable docs | `docs/` | `versioned_docs/version-<highest>/` |
| API reference content | Edit Python docstrings in main repo | — |

Every page requires frontmatter (docs-website/CONTRIBUTING.md:87):

```md
---
title: "Page Title"
id: "page-id"
description: "One to two sentences describing the page content for SEO and previews"
slug: "/target-url"
---
```

Frontmatter fields: `title`, `id`, `description`, `slug` (docs-website/CONTRIBUTING.md:96). Navigation: narrative docs edit `sidebars.js` category `items: ['concepts/pipelines', 'concepts/your-new-page']`; API reference edits `reference-sidebars.js` (mostly auto-generated) (docs-website/CONTRIBUTING.md:109). Cross-section links must use absolute prefixes `/docs/` or `/reference/`, never relative `../../reference/`; explicit anchors use `## Installation {#install-guide}` (docs-website/CONTRIBUTING.md:137).

Templates in `docs/_templates/`: `component-template.mdx` (key-value table with `Most common position in a pipeline`, `Mandatory init variables`, `Mandatory run variables`, `Output variables`, `API reference`, `GitHub link`, `Package name`, then `## Overview`, `## Usage`, `### On its own`, `### In a pipeline`) and `document-store-template.mdx` (`## Description`, `## Initialization`, `## Supported Retrievers`, `## Link to GitHub`) (docs-website/docs/_templates/component-template.mdx:1, docs-website/docs/_templates/document-store-template.mdx:1). Do not commit new docs under `_templates/` or leave placeholders (docs-website/CONTRIBUTING.md:196).

## Narrative docs (`docs/`)
Concepts, overviews, deployment, and component guides versioned as `current`/`next`.

Examples present in chunk: `concepts/agents/choosing-between-pipelines-and-agents.mdx` (frontmatter `id: choosing-between-pipelines-and-agents`, `slug: "/choosing-between-pipelines-and-agents"`), `concepts/agents/multi-agent-systems.mdx` (`AgentTool` coordinator/specialist, `tool_concurrency_limit` default `4`), `concepts/agents.mdx` (`id: agents`, `slug: "/agents"`), `concepts/components/custom-components.mdx` (`@component`, `run()`, `set_input_type`/`set_input_types`, `@component.output_types`/`set_output_types`), `concepts/components/supercomponents.mdx` (`@super_component` with `pipeline` attribute, `input_mapping`/`output_mapping`, e.g. `input_mapping = {"query": ["retriever.query", "prompt.query"]}`), `concepts/components.mdx` (`id: components`, `run()` + `warm_up()` lazy semantics) (docs-website/docs/concepts/agents/choosing-between-pipelines-and-agents.mdx:1, docs-website/docs/concepts/components/supercomponents.mdx:10, docs-website/docs/concepts/components.mdx:20).

`sidebars.js` root starts (docs-website/sidebars.js:3):

```js
export default {
  docs: [
    { type: 'doc', id: 'intro', label: 'Introduction' },
    { type: 'category', label: 'Get Started',
      items: ['overview/installation',
        { type: 'doc', id: 'overview/get-started', label: 'Quickstart' },
        'overview/docs-mcp-server', ... ] },
```

## API reference (`reference/`)
Auto-synced from Python docstrings; manual edits overwritten.

`CONTRIBUTING.md` forbids manually editing `reference/` or `reference_versioned_docs/` (docs-website/CONTRIBUTING.md:220). Chunk includes `reference/haystack-api/*_api.md` (e.g. `agents_api.md` with `id: agents-api`, `slug: "/agents-api"`) and `reference/integrations-api/*.md`, plus `reference/index.mdx` and `reference-sidebars.js` (docs-website/reference/haystack-api/agents_api.md:1, docs-website/reference-sidebars.js:1).

## Versioning
`docs/` is unstable/next (`main`); `versioned_docs/version-X.Y/` holds stable snapshots; highest number is current stable (docs-website/CONTRIBUTING.md:237). Release automation: `promote_unstable_docs.yml`, `minor_version_release.yml` create snapshots and PRs; contributors do not manually version (docs-website/README.md:143). Versioned navigation duplicates per release in `versioned_sidebars/version-X.Y-sidebars.json` (e.g. `version-2.18` through `version-3.3`) with `versions.json` / `reference_versions.json` manifests (docs-website/versions.json:1, docs-website/reference_versions.json:1).

## Server endpoints (`api/`)
Vercel functions; `api/` files become HTTP endpoints automatically.

`api/mcp.ts` (`/api/mcp`) sets CORS (`Access-Control-Allow-Origin: *`, `Access-Control-Allow-Methods: POST, OPTIONS`, exposes `Mcp-Session-Id`), handles `OPTIONS` 204 and non-`POST` 405, requires `MCP_WORKSPACE_ID` + `SEARCH_API_TOKEN`, forwards JSON-RPC unchanged to `https://api.cloud.deepset.ai/api/v2/workspaces/${MCP_WORKSPACE_ID}/mcp` with `Authorization: Bearer ${SEARCH_API_TOKEN}`, `X-Client-Source: haystack-docs`, forwarded `Mcp-Session-Id`/`Mcp-Protocol-Version`, then passes status/content-type/body through (docs-website/api/mcp.ts:1, docs-website/api/mcp.ts:23, docs-website/api/mcp.ts:33).

`api/search.ts` requires `query` (400 if missing), requires `SEARCH_API_WORKSPACE`/`SEARCH_API_DEPLOYMENT`/`SEARCH_API_TOKEN` (500 if missing), creates `search_sessions` then posts `{queries: [query], search_session_id}` (+ optional `meta.type == filter` when `filter !== "all"`) to `${DEEPSET_API_BASE}/workspaces/.../deployments/.../chat` (docs-website/api/search.ts:11, docs-website/api/search.ts:17, docs-website/api/search.ts:36). `api/tsconfig.json` targets `ES2021`, `module: commonjs`, `strict: true` (docs-website/api/tsconfig.json:1). `api/well-known.ts` returns JSON `404` `{}` with `Cache-Control: public, max-age=3600` so MCP/OAuth probes (RFC 9728) do not JSON-parse an HTML 404 (docs-website/api/well-known.ts:1, docs-website/api/well-known.ts:9).

## Custom frontend (`src/`), plugins, and scripts
`src/components/`: `ClickableImage` (`src="/img/pipeline-architecture.png"`, `size="large"` for zoomable), `CopyDropdown`, `PlatformBadge`, `ProductOnly`, `YoutubeEmbed` (docs-website/CONTRIBUTING.md:355, docs-website/src/components/ClickableImage/index.tsx:1). `src/remark/versionedReferenceLinks.js` implements `versionedReferenceLinks()` visiting `link`/`linkReference` nodes and prefixing with `/next/` for `current` or `/${version}/` otherwise, skipping latest (docs-website/src/remark/versionedReferenceLinks.js:36, docs-website/src/remark/versionedReferenceLinks.js:48). `src/theme/` overrides `CodeBlock` (hide language badge on 1-line, hide actions on 2-line), `DocItem/Content`, `DocItem/Footer`, `Html`, `MDXComponents`, `NavbarItem/DocNavbarItem`, `NavbarItem/DocsVersionDropdownNavbarItem`, `Root`, `SearchBar`, plus `src/css/custom.css`, `src/pages/index.js`/`versions.js`, `plugins/txtLoaderPlugin.js` (`test: /\.txt$/i`, `type: 'asset/source'`) (docs-website/src/theme/CodeBlock/index.js:1, docs-website/plugins/txtLoaderPlugin.js:1).

`scripts/test_python_snippets.py` scans `docs`/`versioned_docs` for ` ```python`/` ```py` fences (`FENCE_START_RE`), honors `TEST_IGNORE_MARK`, `TEST_CONCEPT_MARK`, `TEST_RUN_MARK`, `TEST_REQUIRE_FILES_PREFIX`, blocks `UNSAFE_PATTERNS` (`os.system(`, `subprocess.`, `shutil.rmtree(`, `Popen(`, `rm -rf`), executes in subprocess temp files with timeout and GitHub annotations (docs-website/scripts/test_python_snippets.py:11, docs-website/scripts/test_python_snippets.py:70). `scripts/setup-dev.sh` and `scripts/extract_sidebar.mjs` support local setup and sidebar extraction (docs-website/scripts/setup-dev.sh:1, docs-website/scripts/extract_sidebar.mjs:1). `llms.txt` is generated on `npm run start`/`npm run build` or `npm run generate-llms-txt` at site root `/llms.txt` (docs-website/README.md:161).

Truncated in chunk — contents not verified: `CONTRIBUTING.md` tail after images; `docs/concepts/agents/multi-agent-systems.mdx`, `docs/concepts/data-classes/chatmessage.mdx`, `docs/concepts/document-store/choosing-a-document-store.mdx`, `docs/concepts/pipelines/creating-pipelines.mdx`, `docs/concepts/pipelines/pipeline-loops.mdx`, `docs/concepts/pipelines.mdx`, `docs/overview/get-started.mdx`, `docs/overview/migrating-from-langgraphlangchain-to-haystack.mdx`, `docs/overview/migration.mdx`, `docs/overview/platform-components.mdx`, `docs/pipeline-components/agents-1/agent-pack/advanced-rag-agent.mdx`, `docs/pipeline-components/agents-1/agent.mdx`, `docs/pipeline-components/agents-1/hooks.mdx`, `docs/pipeline-components/agents-1/human-in-the-loop.mdx`, `docs/pipeline-components/agents-1/state.mdx`, `docs/pipeline-components/agents-1/tool-result-offloading.mdx`, `docs/pipeline-components/builders/chatpromptbuilder.mdx`, plus the same titles under every `versioned_docs/version-2.18`–`version-3.3` tree and all `versioned_sidebars/*.json` bodies, each marked `... (truncated, N more characters)` in the chunk.

**Covers:** docs-website/README.md, CONTRIBUTING.md, AGENTS.md, CLAUDE.md, .gitattributes, .gitignore, docusaurus.config.js, package.json, vercel.json, versions.json, reference_versions.json, reference-sidebars.js, sidebars.js, versioned_sidebars/, api/mcp.ts, api/search.ts, api/well-known.ts, api/tsconfig.json, plugins/txtLoaderPlugin.js, src/components/, src/css/custom.css, src/pages/, src/remark/versionedReferenceLinks.js, src/theme/, scripts/extract_sidebar.mjs, scripts/setup-dev.sh, scripts/test_python_snippets.py, ruff.toml, docs/_templates/, docs/concepts/, docs/overview/, docs/development/, docs/document-stores/, docs/memory-stores/, docs/optimization/, docs/pipeline-components/, docs/token-counters/, docs/tools/, docs/production-usage.mdx, docs/intro.mdx, reference/haystack-api/, reference/integrations-api/, reference/index.mdx, versioned_docs/
