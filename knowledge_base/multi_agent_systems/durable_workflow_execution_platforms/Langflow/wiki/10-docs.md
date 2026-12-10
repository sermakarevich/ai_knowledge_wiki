> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the Docusaurus 3 static site that builds, versions, and publishes all Langflow product documentation, API references, and contributor guides.
## Key points
- The site is built with Docusaurus 3 and served from the `docs/` directory with `npm install`, `npm run start`, `npm run build`, and `npm run serve` (chunks/10-docs.md:303-327).
- MDX pages embed live repo source via `raw-loader` plus the `CodeBlock` component, e.g. `import customComponent from "!!raw-loader!@langflow/src/lfx/src/lfx/custom/custom_component/custom_component.py"` (chunks/10-docs.md:331-340).
- Versioning is configured in `docusaurus.config.js` with `lastVersion`, per-version `label`/`path`, `npm run docs:version -- 1.9.0`, and removal via deleting `versioned_docs/`, `versioned_sidebars/`, `versions.json` (chunks/10-docs.md:344-386).
- The published config sets `title: "Langflow Documentation"`, `url: "https://docs.langflow.org"`, `organizationName: "langflow-ai"`, `onBrokenLinks: "throw"`, and `routeBasePath: "/"` with `sidebarPath: require.resolve("./sidebars.js")` (chunks/10-docs.md:42371-42500).
- API reference pages combine handwritten `.mdx` with generated Redoc specs (`openapi/openapi.json` + `openapi/langflow-workflows-openapi.json`) and trilingual examples in `curl-examples/`, `python-examples/`, `javascript-examples/` plus a `make api_examples_local` harness (chunks/10-docs.md:2990-3018).
- Contributor/agent rules live in `docs/agents/` (`ANTI-PATTERNS.md`, `ARCHITECTURE.md`, `COMPONENTS.md`, `CONTRACTS.md`, `PHILOSOPHY.md`, `TESTING.md`) and define component, contract, and testing boundaries (chunks/10-docs.md:631-1014).
- OpenAPI specs are produced by `docs/openapi/generate_openapi.py` (`create_app().openapi()`, `$defs` hoisting, description stripping) while `fetch_openapi_spec.py` only syncs external SDK specs from `langflow-ai/sdk` (chunks/10-docs.md:43483-43670).
- Accessibility is enforced by `aceconfig.js` (`ruleArchive: "19May2026"`, `policies: ["IBM_Accessibility"]`, `failLevels: ["violation"]`) and `scripts/a11y-ci.sh` which serves the build and scans `/`, `/get-started-quickstart`, `/api-request`, `/api` (chunks/10-docs.md:603-629).
---
## Site scaffold and build
> This website is built using [Docusaurus 3](https://docusaurus.io/), a modern static website generator. (chunks/10-docs.md:303-305)

| Command | Purpose |
|---|---|
| `npm install` | Installation (chunks/10-docs.md:307-311) |
| `npm run start` | Local dev server with live reload (chunks/10-docs.md:313-319) |
| `npm run build` | Generates static content into `build/` (chunks/10-docs.md:321-327) |
| `npm run serve` | Serves `build/` output (chunks/10-docs.md:327) |
| `USE_SSH=true npm run deploy` / `GIT_USER=<Your GitHub username> npm run deploy` | GitHub Pages deploy to `gh-pages` (chunks/10-docs.md:393-407) |

Verbatim config excerpts:

```js
title: "Langflow Documentation",
tagline: "Langflow is a low-code app builder for RAG and multi-agent AI applications.",
url: "https://docs.langflow.org",
onBrokenLinks: "throw",
onBrokenAnchors: "warn",
organizationName: "langflow-ai",
projectName: "langflow",
``` (chunks/10-docs.md:42385-42405)

```js
docs: {
  routeBasePath: "/",
  sidebarPath: require.resolve("./sidebars.js"),
  sidebarCollapsed: true,
  lastVersion: "1.12.0",
  versions: {
    current: { label: "1.13.x (Next)", path: "next" },
    "1.12.0": { label: "1.12.x", path: "" },
    "1.11.0": { label: "1.11.x", path: "1.11.0" },
    "1.10.0": { label: "1.10.x", path: "1.10.0" },
    "1.9.0": { label: "1.9.x", path: "1.9.0" },
    "1.8.0": { label: "1.8.x", path: "1.8.0" },
  },
},
``` (chunks/10-docs.md:42490-42530)

`package.json` pins `langflow-docs` with `name: "langflow-docs"`, `volta.node: "22.22.0"`, deps `@docusaurus/core 3.9.2`, `@docusaurus/preset-classic 3.9.2`, `redocusaurus 2.5.0`, `raw-loader ^4.0.2`, `tailwindcss ^3.4.4` (chunks/10-docs.md:44129-44200).

`sidebars.js` defines `module.exports = { docs: [...] }` with `Build` / `Develop & Deploy` group labels and categories `Get started`, `Flows`, `Agents`, `Model Context Protocol (MCP)`, `Develop` (chunks/10-docs.md:44369-44460).

`versions.json` lists `["1.12.0", "1.11.0", "1.10.0", "1.9.0", "1.8.0"]` with matching `versioned_docs/` and `versioned_sidebars/` snapshots (chunks/10-docs.md:216486-216496).

## Content: guides and product documentation
Live `docs/docs/` covers `Get-Started/`, `Flows/`, `Agents/`, `Components/`, `Develop/`, `Deployment/`, `Lfx/`, `Support/`, `Tutorials/`, `Configuration/`, plus `_partial-*.mdx` shared snippets (chunks/10-docs.md:1100-4350).

Embed pattern:

```mdx
import CodeBlock from "@theme/CodeBlock";
import customComponent from "!!raw-loader!@langflow/src/lfx/src/lfx/custom/custom_component/custom_component.py";

<CodeBlock language="python" title="CustomComponent metadata (from codebase)">
  {customComponent}
</CodeBlock>
``` (chunks/10-docs.md:333-340)

Versioning workflow: snapshot with `npm run docs:version -- 1.9.0`, update `docusaurus.config.js` `lastVersion`/`versions` with `.x` labels, test with `npm run build` + `npm run serve`, then PR to main (chunks/10-docs.md:346-377).

## API reference and runnable examples
`docs/docs/API-Reference/` holds `api-build.mdx`, `api-files.mdx`, `api-flows-run.mdx`, `api-flows.mdx`, `api-governance-policy.mdx`, `api-logs.mdx`, `api-monitor.mdx`, `api-openai-responses.mdx`, `api-projects.mdx`, `api-users.mdx`, `workflows-api.mdx`, `typescript-client.mdx` (chunks/10-docs.md:3018-3100).

Each `.mdx` imports examples via `!!raw-loader!@site/docs/API-Reference/...` and renders `Tabs` (`Python` / `JavaScript` / `curl`) with `CodeBlock` results (chunks/10-docs.md:3040-3120).

> The `/build` endpoints are used by Langflow's frontend visual editor code. ... To run flows in your apps, see [Flow trigger endpoints](/api-flows-run). (chunks/10-docs.md:3060-3070)

Test harness (`docs/docs/API-Reference/README.md`):

```bash
make api_examples_local
make api_examples_local suites=python
make api_examples_local suites=javascript
make api_examples_local suites=curl
``` (chunks/10-docs.md:2990-3010)

Streaming, sync, background-poll, and AG-UI parse workflow examples are listed as not executed in the harness (chunks/10-docs.md:3010-3018).

## Agent contributor guides (`docs/agents/`)
| File | Job |
|---|---|
| `ANTI-PATTERNS.md` | 15 don't/do rules plus before-claiming-done checklist (`make format_backend`, regenerate starters, no `wip` commits) (chunks/10-docs.md:631-713) |
| `ARCHITECTURE.md` | One-way graph `frontend ──HTTP──▶ langflow-base ──may import──▶ lfx`; `lfx` must not import `langflow.*`; v1 additive-only vs v2 redesign surface (chunks/10-docs.md:715-810) |
| `COMPONENTS.md` | Components live in `src/lfx/src/lfx/components/<category>/`; frozen class/`name`/input/output/default contract; `legacy=True` + `replacement` migration (chunks/10-docs.md:812-953) |
| `CONTRACTS.md` | 15-row user-facing contract table (component identity, flow JSON, REST, MCP `tool_mode`, `Message`/`Data` schema, env vars, DB/alembic, starter JSON) (chunks/10-docs.md:955-1014) |
| `PHILOSOPHY.md` | Visual-flow-builder-first tenets; flows are persisted user artifacts (chunks/10-docs.md:1017-1053) |
| `TESTING.md` | Avoid-mocking policy; `client`, `ComponentTestBase{,WithClient,WithoutClient}`, `MockLanguageModel`, `@pytest.mark.api_key_required` (chunks/10-docs.md:1055-1120) |

## Theming, components, and plugins (`docs/src/`, `docs/css/`)
`docs/src/components/` provides `Callout.tsx`, `Card.tsx`, `Cards.tsx`, `ChatWidget/index.tsx`, `CopyPageButton.tsx`, `Frame.tsx`, `PageFeedback.tsx`, `Steps.tsx`, `Video.tsx`, `icon/index.tsx` (chunks/10-docs.md:45107-45900).

`docs/src/theme/` overrides `Admonition/Icon/Tip.js`, `ColorModeToggle/`, `DocBreadcrumbs/Items/Home/`, `DocItem/Layout/`, `DocRoot/Layout/Sidebar/`, `Footer.js`, `SearchBar/`, `TabItem/`, `ZoomableImage.js`, `prism-include-languages.js` (chunks/10-docs.md:46350-48100).

`docs/src/plugins/` holds `rehypeWbrUnderscore.js`, `segment/` (`analytics-helpers.js`, `analytics-page.js`, `data-attribute-tracking.js`, `index.js`), wired in config as `["./src/plugins/segment", { segmentPublicWriteKey: process.env.SEGMENT_PUBLIC_WRITE_KEY, allowedInDev: true }]` with `rehypePlugins: [rehypeWbrUnderscore]` (chunks/10-docs.md:45903-46349).

`docs/css/` holds `code.css`, `components.css`, `custom.css`, `layout.css`, `navbar.css`, `redocusaurus.css`, `sidebar.css`, `tokens.css`, `typography.css`, loaded via `customCss: [require.resolve("./css/custom.css")]` (chunks/10-docs.md:1223-2990).

## OpenAPI generation (`docs/openapi/`)
`generate_openapi.py` imports `create_app` from `langflow.main`, calls `app.openapi()`, strips description whitespace (`_clean_descriptions`), hoists `$defs` into `components.schemas` (`_collect_and_rewrite_defs`, `_normalize_defs`), and writes `openapi.json` with `--output/-o` (chunks/10-docs.md:43549-43670).

`fetch_openapi_spec.py` pulls `langflow-workflows-openapi.json` and `langflow-openapi.json` from `REPO = "langflow-ai/sdk"`, `BRANCH = "main"`, `SPECS_DIR = "specs"` via GitHub contents API; documented as not used by the main generation workflow (chunks/10-docs.md:43483-43549).

`langflow-workflows-openapi.json` declares `"openapi": "3.1.0"`, `"title": "Langflow V2 Workflow API"`, `"version": "1.12.0"` (chunks/10-docs.md:43670-44129).

## Investigations and support docs
`DEPRECATED_MACOS_SUPPORT_INVESTIGATION.md` (307 lines) recommends dropping macOS x86_64 by Langflow 2.0/Q4 2026, with platform-marker, CI-cost, and deprecation tables (chunks/10-docs.md:47-297).

`TORCH_MACOS_AMD64_PYTHON313_INVESTIGATION.md` (189 lines) attributes the `macos-latest-large` + Python 3.13 failure to PyTorch dropping x86_64 wheels after 2.2.2 and proposes Options A–D (exclude extras, compound markers, drop CI target, status quo) (chunks/10-docs.md:410-601).

`docs/docs/Support/` includes `macos-support-matrix.mdx`, `release-notes.mdx` (191 lines), `troubleshooting.mdx` (815 lines), `contributing-github-issues.mdx`, `luna-for-langflow.mdx` (chunks/10-docs.md:40500-41000).

## Static assets, features, and QA tooling
`docs/static/` holds `CNAME`, `llms.txt`, `llms-full.txt`, and `files/` (`AssemblyAI_Flow.json`, `customer_orders.csv`, `eval_and_remediate_cleanlab.json`, `fake-resume.txt`) (chunks/10-docs.md:47400-48140).

`docs/features/` holds `durable-execution-hitl.md`, `langflow-assistant.md`, `windows-postgresql-eventloop-fix.md` (chunks/10-docs.md:42850-43483).

`aceconfig.js` pins `ruleArchive: "19May2026"`, `policies: ["IBM_Accessibility"]`, `failLevels: ["violation"]`, `outputFolder: "a11y-results"`, `ignoreArchiveVersionCheck: true` (chunks/10-docs.md:603-629).

`nodeLinker: node-modules` in `.yarnrc.yml`; `node_modules/`, `build/`, `.docusaurus` ignored in `.gitignore` (chunks/10-docs.md:6-45).

## Truncation notice
The chunk records 2992 source files but truncates long-file bodies in place with `... (truncated, N more characters)` markers. Full content was not available for the cut files, so no claims are made beyond their headings here; cut files include `docs/DEPRECATED_MACOS_SUPPORT_INVESTIGATION.md`, `docs/css/redocusaurus.css`, `docs/css/sidebar.css`, `docs/docusaurus.config.js`, `docs/sidebars.js`, `docs/features/langflow-assistant.md`, `docs/static/files/AssemblyAI_Flow.json`, `docs/static/files/eval_and_remediate_cleanlab.json`, most large `docs/docs/**` guides (`api-files.mdx`, `api-monitor.mdx`, `api-openai-responses.mdx`, `api-reference-api-examples.mdx`, `workflows-api.mdx`, `a2a-server.mdx`, `mcp-client.mdx`, `mcp-server.mdx`, bundle/component/develop/deployment/flow/quickstart/troubleshooting pages), and near-all `versioned_docs/**` and `versioned_sidebars/**` snapshots.

**Covers:** `docs/` site scaffold (`docusaurus.config.js`, `sidebars.js`, `package.json`, `README.md`, `versions.json`, `.gitignore`, `.yarnrc.yml`, `babel/tailwind/tsconfig`); `docs/docs/` guides + `API-Reference/` mdx with curl/python/javascript examples; `versioned_docs/` + `versioned_sidebars/` snapshots; `docs/agents/` contributor rules; `docs/src/` components/theme/plugins + `docs/css/`; `docs/openapi/` generation scripts and specs; `docs/features/` notes; `docs/static/` assets; `docs/scripts/a11y-ci.sh` + `aceconfig.js`; root macOS/Torch investigation notes
