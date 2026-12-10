[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# docs
**In one sentence:** The `docs/` component is the Docusaurus-based Dagster documentation site plus its Sphinx-to-MDX API pipeline, reusable MDX components/plugins, and lint/format gates.
## Key points
- The site is a Docusaurus v3 static site (`dagster-docs`, Docusaurus `^3.9.2`) started on port 3050 via `yarn start` and built via `yarn build`, both of which first run `yarn generate-code-imports` (docs/package.json:8-12, docs/CLAUDE.md:26-27).
- API reference is not hand-written MDX: `yarn build-api-docs` runs `scripts/build-api-docs.sh`, which creates a Python 3.11 venv, runs `tox -e sphinx-mdx-local` (or `sphinx-mdx-vercel` on Vercel), and copies `sphinx/_build/mdx/sections/api/*` plus `objects.inv` into `docs/api` and `static/` (docs/scripts/build-api-docs.sh:40-66, docs/README.md:318-324).
- Sphinx (`docs/sphinx/conf.py`) puts every `python_modules/` and `libraries/` folder on `sys.path`, enables `sphinx.ext.autodoc` with Google-style (`napoleon`) docstrings, `sphinx_click.ext`, in-tree `dagster_sphinx` and `sphinxcontrib.mdxbuilder`, and sets `autodoc_default_options = {"members": True, "undoc-members": True}` (docs/sphinx/conf.py:37-95).
- Content lives under `docs/docs/` (guides, deployment, integrations, examples, migration, about, api) with navigation declared in `docs/sidebars.ts` (`docs`, `examples` sidebars; `Getting Started`, `Tutorial`, `Build`, `Automate`, `Operate`, `Log & debug`, `Observe`, `Test`, `Labs`, `About`) and tags in `docs/docs/tags.yml` (`dagster-supported`, `community-supported`, `etl`, `component`, etc.) (docs/docs/about/contributing-docs/index.md:886-896, docs/sidebars.ts:3-100, docs/docs/tags.yml:1-30).
- Code snippets are never pasted: `<CodeExample path="..." language startAfter endBefore title trimMainBlock />` and `<CliInvocationExample path="..." />` resolve `path` relative to `examples/` and are bundled by `scripts/generate-code-imports.js` into `src/code-examples-content.js` via `CODE_EXAMPLE_PATH_MAPPINGS` (docs/docs/about/contributing-docs/formatting-style.md:707-725, docs/scripts/generate-code-imports.js:8-68).
- `<PyObject section module object integration displayText pluralize decorator />` renders validated cross-links to generated API pages, mapping `section: libraries` to `/integrations/libraries/<integration>/<package>` and `graphql`/`dagster_dg` to `/api/<section>/<package>` (docs/src/components/PyObject.tsx:11-46).
- Every page needs front matter `description`; every index page additionally needs `canonicalUrl` and `slug` (enforced by `uv run scripts/check-frontmatter.py`, excluding `docs/partials/`), while prose is linted by Vale (`vale/styles/Dagster/*`, `Terms/*`) and MDX/TS by ESLint+Prettier (docs/scripts/check-frontmatter.py:14-53, docs/.vale.ini:16-34, docs/.eslintrc.js:9-21).
---
## Site scaffold and local workflow
Agent/dev entry points are `docs/CLAUDE.md:1-32` and `docs/README.md:1-35`. Verbatim workflow:

```
yarn install
yarn build-api-docs  # builds Sphinx API docs
yarn start           # rebuilds changed non-API docs and starts local docs server
```

- `yarn start` serves at `http://localhost:3050` (docs/CLAUDE.md:26-27).
- `yarn start` / `yarn build` do **not** rebuild API docs; rerun `yarn build-api-docs` after changing docstrings in `python_modules` or RST in `sphinx/sections` (docs/README.md:324).
- `yarn format` applies Prettier; `uv run scripts/check-frontmatter.py` validates metadata (docs/CLAUDE.md:38-39).
- `yarn build-kinds-tags` regenerates `docs/partials/_KindsTags.md` from `js_modules/ui-core/src/graph/OpTags.tsx` via `scripts/rebuild-kinds-tags.py`, but production builds overwrite it (docs/CLAUDE.md:43, docs/docs/about/contributing-docs/index.md:969-973).
- `docs/Makefile:256-296` adds `ruff_snippets`, `rebuild_kind_tags` (`python scripts/regen_kind_tags.py`), and `regenerate_cli_snippets*` (`tox -e docs_snapshot_update` in `examples/docs_snippets`).

| `package.json` script (docs/package.json:7-24) | Command |
|---|---|
| `start` | `yarn generate-code-imports && docusaurus start -p 3050` |
| `build` | `yarn generate-code-imports && docusaurus build` |
| `build-api-docs` | `./scripts/build-api-docs.sh` |
| `build-kinds-tags` | `./scripts/build-kinds-tags.sh` |
| `generate-code-imports` | `node scripts/generate-code-imports.js` |
| `format` / `format_check` | `prettier --write .` / `prettier --check .` |
| `lint` / `lint-check` | `eslint . --ext=.tsx,.ts,.js,.md,.mdx ...` |
| `vale` | `vale ./docs --ext=.md,.mdx` |
| `test` | `vitest run` |
| `ts` | `tsc -p . --noEmit` |

## Docusaurus configuration and deployment
`docs/docusaurus.config.ts:1-284` hard-codes:

```
const BASE_URL = '/docs/';
title: 'Dagster Docs',
url: 'https://dagster.io',
baseUrl: BASE_URL,
onBrokenLinks: 'throw',
onBrokenAnchors: 'throw',
```

- `markdown.mermaid: true` plus `@docusaurus/theme-mermaid`; Mermaid pinned to `layout: 'dagre', look: 'classic'` (docs/docusaurus.config.ts:23-24, docs/docusaurus.config.ts:100-104).
- Plugins: `docusaurus-plugin-sass`, `docusaurus-plugin-image-zoom`, `./src/plugins/scoutos` (Ask Dagster AI), `./src/plugins/segment`, `./src/plugins/sidebar-scroll-into-view`, `./src/plugins/llms-txt`, plus `docusaurus-lunr-search` only when `VERCEL_ENV !== 'production'` (docs/docusaurus.config.ts:29-50).
- Algolia (`ALGOLIA_APP_ID`, `ALGOLIA_API_KEY`, `ALGOLIA_INDEX_NAME`) loads only for Vercel production; local search uses lunr with `maxHits: 8` and boosts `title: 200, keywords: 75, content: 2` (docs/docusaurus.config.ts:68-90, docs/docs/about/contributing-docs/index.md:1001-1009).
- Navbar items are `User guide → intro`, `Examples → examples/index`, `Deployment → deployment/index`, `Migration → migration/index`, `Integrations → integrations/index`, `API → api/index`, plus a `Versions` dropdown fed by `docs/dagsterVersions.json:1-6` (e.g. `"Version 1.11 (1.11.16)": "https://release-1-11-16.archive.dagster-docs.io/"`) (docs/docusaurus.config.ts:130-165).
- `docs/vercel.ts:1-148` sets `buildCommand: "echo 'Starting build...' && yarn build-api-docs && yarn build-kinds-tags && yarn build"`, `cleanUrls: true`, `trailingSlash: false`, `bulkRedirectsPath: 'redirects'`, rewrite `/docs/:path* → /:path*`, and code-level `routes.redirect(...)` for `/guides`, `/examples`, `/deployment` renames.
- Per-section Vercel bulk redirects live in `docs/redirects/*.json` (`about`, `api`, `dagster-basics-tutorial`, `deployment`, `examples`, `getting-started`, `guides`, `integrations`, `migration`, `root`).
- `docs/sidebars.ts:1-263` defines exactly two top-level sidebars (`docs`, `examples`); most sections use `{type: 'autogenerated', dirName: 'guides/build'}` etc., while `Getting Started` and panel links (Dagster University, full-pipeline panels) are explicit.

## Content corpus
`docs/docs/about/contributing-docs/index.md:880-896` maps sections to directories:

| Section | Directory | Notes |
|---|---|---|
| User guide | `docs/guides` | Build/Automate/Operate/Log-debug/Observe/Test/Labs |
| Getting Started | `docs/getting-started` | quickstart, installation, concepts, AI tools |
| Tutorial | `docs/dagster-basics-tutorial` | `0-projects.md`–`6-custom-components.md` + `index.md` |
| About | `docs/about` | community, contributing, releases, changelog, telemetry, data-portability |
| Examples | `docs/examples` | `best-practices/`, `full-pipelines/` (bluesky, dbt, dagster-plus-deployment, datastage) |
| Deployment | `docs/deployment` | `oss/`, `dagster-plus/`, `execution/`, `troubleshooting/` |
| Migration | `docs/migration` | incl. `airflow-to-dagster/` |
| Integrations | `docs/integrations` + `docs/sphinx/sections/integrations` | 183 narrative + RST pages |
| API | `docs/api` + `docs/sphinx/sections/api` | SDK, CLIs (`dg`, `dagster-cloud`), GraphQL, REST, lifecycle |

- Landing page `docs/docs/intro.md:1-81` uses `slug: /`, `displayed_sidebar: 'docs'` and `<Card label href logo description />` grids for Quickstart / Thinking in Assets / Dagster Plus and Slack / GitHub / YouTube / University.
- `docs/docs/about/releases.md:1244-1309` defines semver for core (`1.x` stable, `Preview`/`Beta`/`Superseded`/`Deprecated` markers) and `0.y.z` for integration libraries, plus Python-version support policy.
- `docs/docs/api/api-lifecycle/index.md:1382-1388` lifecycle table: `Preview` (breaking in patch) / `Beta` (breaking in minor) / `GA` / `Superseded` / `Deprecated` with lifetimes.
- `docs/docs/api/rest-api.md:2412-2424` external-assets REST table: `POST /report_asset_materialization/`, `POST /report_asset_check/`, `POST /report_asset_observation/`; auth via `Dagster-Cloud-Api-Token` header only for Dagster+ (docs/docs/api/rest-api.md:2391-2406).
- `docs/docs/api/graphql/index.md:2138-2351` documents `runsOrError(cursor, limit, filter)`, `repositoriesOrError`, `repositoryOrError(repositorySelector)`, `launchRun(selector, runConfigData)`, `terminateRun(runId)`, `logsForRun` + `capturedLogsMetadata(logKey)`.
- `docs/docs/about/telemetry.md:1321-1336` collects frontend (`https://dagster.io/oss-telemetry.js`) and backend (`$DAGSTER_HOME/logs/`) telemetry, opt-out via `telemetry: {enabled: false}` in `dagster.yaml`.
- Authoring model (`docs/docs/about/contributing-docs/content-model.md:478-532`): `Conceptual` ("What/why"), `Procedural` ("How do I"), `Reference` ("What are the pieces"), combinable per page.
- Style mandates active voice, no `very/easy/simply`, bold-colon rule `**A bold item:** More text`, defined-before-use acronyms, `:::note|tip|info|warning|danger` admonitions with blank lines, and Mermaid palette `primaryColor: '#4F43DD'` (docs/docs/about/contributing-docs/formatting-style.md:550-813).

Truncated in chunk (contents not guessed): `docs/docs/about/contributing-docs/formatting-style.md`, `docs/docs/api/rest-api.md`, `docs/docs/deployment/dagster-plus/authentication-and-access-control/rbac/user-roles-permissions.md`, `docs/docs/deployment/dagster-plus/deploying-code/branch-deployments/configuring-branch-deployments.md`, `docs/docs/deployment/dagster-plus/deploying-code/branch-deployments/testing-against-prod-data.md`, `docs/docs/deployment/dagster-plus/deploying-code/full-deployments/full-deployment-settings-reference.md`, `docs/docs/deployment/dagster-plus/hybrid/amazon-ecs/configuration-reference.md`, `docs/docs/deployment/dagster-plus/hybrid/architecture.md`, `docs/docs/deployment/dagster-plus/hybrid/kubernetes/setup.md`, `docs/docs/deployment/dagster-plus/hybrid/multiple.md`.

## API-docs pipeline (Sphinx to MDX)
`docs/sphinx/conf.py:37-95`, `docs/pyproject.toml:1-110`, `docs/tox.ini:1-45`:

```
extensions = ["sphinx.ext.autodoc", "sphinx.ext.autosectionlabel",
  "sphinx.ext.napoleon", "sphinx.ext.viewcode",
  "sphinx_click.ext", "dagster_sphinx",
  "sphinx_toolbox.collapse", "sphinxcontrib.mdxbuilder"]
autodoc_default_options = {"members": True, "undoc-members": True}
autodoc_member_order = "groupwise"
```

- `sys.path` injection covers all `python_modules/*` + `libraries/*` minus `dagster-test`, plus `./_ext` (docs/sphinx/conf.py:20-37).
- Heavy third-party imports are stubbed via `autodoc_mock_imports` (`airflow`, `docker`, `kubernetes`, `databricks`, etc.) (docs/sphinx/conf.py:110-130).
- MDX output gets `mdx_title_suffix = ""`, `mdx_title_meta` / `mdx_description_meta` suffixes (docs/sphinx/conf.py:88-94).
- `tox -e sphinx-mdx-local` runs `sphinx-build -M clean` then `sphinx-build -M mdx ... -W` (no `-j`); `sphinx-mdx-vercel` adds `-j auto` (docs/tox.ini:29-45).
- `build-api-docs.sh` installs `uv`, pins `python 3.11`, `uv pip install tox`, then copies `sphinx/_build/mdx/sections/api/dagster`, `.../integrations/libraries`, `.../api/clis`, `.../api/graphql` into `docs/` and `objects.inv` into `static/` (docs/scripts/build-api-docs.sh:14-66).
- Tox wrapper deps (`docs/pyproject.toml:14-60`) include in-tree `dagster-sphinx`, `sphinx-click`, `sphinxcontrib-mdxbuilder` plus real `dagster`, `dagster-graphql`, `dagster-pipes`, `dagster-webserver`, `dagster-dg-core`, `dagster-cloud-cli`, and integration libs needed at import time.
- RST sources: `docs/sphinx/sections/api/dagster/*.rst` (assets, ops, jobs, resources, schedules-sensors, pipes, etc.), `.../api/clis/*.rst`, `.../api/graphql/dagster-graphql.rst`, `.../integrations/libraries/*/*.rst` (93 files); generated `.mdx` under `docs/api/**` is git-ignored except `index.md` (`docs/docs/api/**/​.gitignore:1-3`).
- In-tree extensions: `sphinx/_ext/dagster-sphinx/dagster_sphinx/__init__.py:1-297` (`DagsterClassDocumenter` filtering to `@public` members, `process_docstring` injecting preview/beta/superseded/deprecated flags, `fix_inventory_uris` stripping `sections/` prefix), `sphinx/_ext/sphinx-click` (635-line `ext.py` for Click CLIs), `sphinx/_ext/sphinx-mdx-builder` (MDX builder/writer, 1253-line `writers/mdx.py`).

## Reusable components and plugins
`docs/src/components/CodeExample.tsx:1-148` exact props:

| Prop | Meaning |
|---|---|
| `path` | snippet path relative to `examples/` (required) |
| `language` (default `'python'`) | CodeBlock language |
| `title` | CodeBlock title |
| `lineStart` / `lineEnd` | numeric slice |
| `startAfter` / `endBefore` | marker-comment slice |
| `dedent` (default `0`) | strip N leading spaces |
| `trimMain` (default `true`) | drop `if __name__ == "__main__":` tail via `trimMainBlock` |

- Client loads via `CODE_EXAMPLE_PATH_MAPPINGS[path]()` (`!!raw-loader!/../examples/<path>`) with `Suspense`; `filterComments` strips `# noqa|type: ignore|isort` (docs/src/components/CodeExample.tsx:60-148, docs/src/utils/codeExampleUtils.ts:1-28, docs/scripts/generate-code-imports.js:55-68).
- `CliInvocationExample` takes `path` (bash command + blank-line-separated output) or inline `contents="uv add dagster-sling"` (docs/docs/about/contributing-docs/formatting-style.md:689-703, docs/src/components/CliInvocationExample.tsx:1-63).
- Other components: `PyObject` (above), `Changelog`/`ChangelogTOC`, `Cards`/`Card`, `CodeReferenceLink` (version-aware GitHub link via `useDocsPreferredVersion`), `PackageInstall`, `WideContent(maxSize?: 1000|1100|1200|1300)` (docs/src/components/Cards.tsx:1-27, docs/src/components/Changelog.tsx:1-76, docs/src/components/CodeReferenceLink.tsx:1-35, docs/src/components/WideContent.tsx:1-16).
- `docs/src/plugins/llms-txt/index.ts:1-83` `loadContent` concatenates non-`partials` `.mdx` into `llms-full.txt` and `postBuild` writes `llms.txt` as `# <title>\n## Docs\n- [<title>](<path>): <description>` from Docusaurus route props; descriptions come from front matter (docs/docs/about/contributing-docs/formatting-style.md:824).
- `remark-jsx-img-base-url.js` prefixes JSX `<img src="/...">` with `baseUrl`; `scoutos/index.js:1-184` injects `<co-pilot copilot_id="dagster">` Ask-AI button; `segment/index.js`, `sidebar-scroll-into-view/index.js`, `osano/index.js` handle analytics/scroll/cookies (docs/src/plugins/remark-jsx-img-base-url.js:1-25, docs/src/plugins/scoutos/index.js:20-60).
- `docs/scripts/rebuild-kinds-tags.py:1-155` parses `js_modules/ui-core/src/graph/OpTags.tsx`, groups `SPECIAL_KIND_ORDERS` (bronze/silver/gold; dag/task; table/view/dataset/...; csv/pdf/yaml), and writes `KIND_LINE = '| `{kind}`...| <img src="{image}" ... />|'` rows to `docs/partials/_KindsTags.md` plus icons to `static/images/guides/build/assets/metadata-tags/kinds/icons`.

## Quality gates and style
- `docs/scripts/check-frontmatter.py:14-53`: globs `docs/**/*.md|mdx`, skips `docs/partials/`, fails (`sys.exit(1)`) if any page lacks `description` or any `index` page lacks `canonicalUrl`/`slug`.
- `docs/.vale.ini:16-34`: `StylesPath = "vale/styles"`, `MinAlertLevel = suggestion`, `Vocab = Dagster`, `[formats] mdx = md`, `BasedOnStyles = Dagster, Terms, Vale` for `*.{md,mdx,rst}`, with `TokenIgnores` for backticks, `[...](...)`, `\{...\}`, `<Tabs|TabItem|details|summary>`.
- `vale/styles/Dagster/*` (acronyms, british→US e.g. `colour→color`, `chars-eol-whitespace`, `dashes`, `gender`, `heading-characters`, `hyphens`, `latin`, `link-text`, `oxford`, `repeated-words`, `spacing`) plus `Terms/{dagster,dagster-ui,engineering,words}.yml` and `config/vocabularies/Dagster/{accept,reject}.txt`.
- `docs/.eslintrc.js:9-36`: `@babel/eslint-parser`, `plugin:react/recommended`, `plugin:@docusaurus/recommended`, `plugin:mdx/recommended`, `plugin:prettier/recommended`; `react/react-in-jsx-scope: off`; MDX overrides disable `react/jsx-no-undef`, `react/no-unescaped-entities`.
- `docs/.prettierrc.js:12-30`: `bracketSpacing: false, bracketSameLine: true, singleQuote: true, trailingComma: 'all', printWidth: 120`; `docs/**/*.md|mdx` use `parser: 'mdx', proseWrap: 'preserve'`; `docs/.prettierignore:1-12` skips `sphinx/`, `build/`, `partials/_KindsTags.md`.
- `docs/.remarkrc.js:1-4`: `plugins: ['remark-frontmatter']`; `docs/.yarnrc.yml:1-5`: `nodeLinker: node-modules`, `yarnPath: .yarn/releases/yarn-4.14.1.cjs`.

**Covers:** `docs/CLAUDE.md`, `docs/README.md`, `docs/Makefile`, `docs/package.json`, `docs/docusaurus.config.ts`, `docs/sidebars.ts`, `docs/vercel.ts`, `docs/dagsterVersions.json`, `docs/redirects/`, `docs/docs/` (about, api, dagster-basics-tutorial, deployment, examples, getting-started, guides, integrations, migration, `intro.md`, `tags.yml`, `partials/`), `docs/sphinx/` (`conf.py`, `index.rst`, `sections/api`, `sections/integrations`, `_ext/dagster-sphinx`, `_ext/sphinx-click`, `_ext/sphinx-mdx-builder`), `docs/scripts/` (`build-api-docs.sh`, `build-kinds-tags.sh`, `check-frontmatter.py`, `generate-code-imports.js`, `rebuild-kinds-tags.py`, `vercel-validate-redirects.js`), `docs/src/` (`components/`, `plugins/`, `theme/`, `utils/codeExampleUtils.ts`, `presets/`, `styles/`, `clientModules/`), `docs/tox.ini`, `docs/pyproject.toml`, `docs/.vale.ini`, `docs/vale/styles/`, `docs/.eslintrc.js`, `docs/.prettierrc.js`, `docs/.yarnrc.yml`
