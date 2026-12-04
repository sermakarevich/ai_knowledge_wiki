> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .github
**In one sentence:** The `.github/` component defines all repository automation for langgraphjs — issue intake, shared CI setup, dependency updates, lint/release/test workflows, and contribution templates.
## Key points
- `ISSUE_TEMPLATE/bug-report.yml` enforces a structured bug intake with required checkboxes, reproduction code, description, and system info, and labels new reports `02 Bug Report` (`.github/ISSUE_TEMPLATE/bug-report.yml:11`, `.github/ISSUE_TEMPLATE/bug-report.yml:32-47`, `.github/ISSUE_TEMPLATE/bug-report.yml:48-82`, `.github/ISSUE_TEMPLATE/bug-report.yml:107-132`).
- `ISSUE_TEMPLATE/config.yml` disables blank issues (`blank_issues_enabled: false`) and routes docs issues and general support to the docs repo and LangChain Forum (`.github/ISSUE_TEMPLATE/config.yml:1-9`).
- `ISSUE_TEMPLATE/privileged.yml` restricts a free-form issue path to maintainers or maintainer-invited reporters via a required confirmation checkbox (`.github/ISSUE_TEMPLATE/privileged.yml:1-26`).
- `actions/setup-and-build/action.yml` provides a reusable composite action with `node-version` (default `22.14.0`) and `artifact-name` inputs that installs pnpm/Node, runs `pnpm install --frozen-lockfile`, and either restores a `build-artifacts.tar.gz` or runs `pnpm build` (`.github/actions/setup-and-build/action.yml:5-13`, `.github/actions/setup-and-build/action.yml:15-41`).
- `dependabot.yml` schedules monthly `npm`, `github-actions`, and `docker` updates with named groups (`langchain`, `angular`, `svelte`, `vue`, `react`, `vite-vitest`, `typescript-eslint`, `database`, `hono`, `zod`, `openai`, `cli-tools`, `types`, `minor-and-patch`, `major`) and splits non-grouped updates into `minor-and-patch` vs `major` (`.github/dependabot.yml:31-60`, `.github/dependabot.yml:348-376`, `.github/dependabot.yml:378-399`).
- `workflows/ci.yml` implements a two-stage pipeline on `push: main` / `pull_request` / `workflow_dispatch` where `lint`, `format`, and `build` run in parallel, `build` publishes a 1-day `build-artifacts` archive plus `pkg.pr.new` previews, and `test`, `browser-tests`, and `environment-tests` all require the first stage (`.github/workflows/ci.yml:29-33`, `.github/workflows/ci.yml:451-454`, `.github/workflows/ci.yml:495-529`, `.github/workflows/ci.yml:533-590`).
- `workflows/dependabot-auto-merge.yml` auto-approves only guarded Dependabot PRs (`pull_request_target`, non-draft, same-repo) by classifying semver type, dependency type, ecosystem, group, maintainer changes, sensitive package terms, changed-file count (>40 denied), and sensitive paths before `gh pr review --approve` + `gh pr merge --auto --squash` (`.github/workflows/dependabot-auto-merge.yml:598-614`, `.github/workflows/dependabot-auto-merge.yml:665-706`, `.github/workflows/dependabot-auto-merge.yml:710-786`, `.github/workflows/dependabot-auto-merge.yml:812-832`).
- `workflows/release.yml`, `pr_lint.yml`, `deploy_docs.yml`, `test-browser.yml`, and `test-exports.yml` cover changesets npm publishing, Conventional Commits PR-title lint, GitHub Pages docs redirects, path-filtered framework browser tests, and Docker-based export-matrix tests respectively (`.github/workflows/release.yml:1059-1070`, `.github/workflows/pr_lint.yml:952-1006`, `.github/workflows/deploy_docs.yml:895-915`, `.github/workflows/test-browser.yml:1101-1144`, `.github/workflows/test-exports.yml:1221-1289`).
---
## Issue templates
Covers `ISSUE_TEMPLATE/bug-report.yml`, `ISSUE_TEMPLATE/config.yml`, `ISSUE_TEMPLATE/privileged.yml`.

Bug report front-matter and routing:

```yaml
name: "🐛 Bug Report"
description: Report a bug in LangGraph.js. To report a security issue, please instead use the security option below. For questions, please use the GitHub Discussions.
labels: ["02 Bug Report"]
```

Required pre-filing checkboxes (`id: checks`):

```yaml
options:
  - label: I added a very descriptive title to this issue.
    required: true
  - label: I searched the LangGraph.js documentation with the integrated search.
    required: true
  - label: I used the GitHub search to find a similar question and didn't find it.
    required: true
  - label: I am sure that this is a bug in LangGraph.js rather than my code.
    required: true
  - label: The bug is not resolved by updating to the latest stable version of LangGraph (or the specific integration package).
    required: true
```

Required inputs:

| Field `id` | `label` | Required | Notes |
|---|---|---|---|
| `reproduction` | Example Code | yes | Minimal reproducible example, `typescript`-tagged code block |
| `error` | Error Message and Stack Trace (if applicable) | no | Full message + stack trace placeholder |
| `description` | Description | yes | What doing / expect / actually happens |
| `system-info` | System Info | yes | `npx @langchain/langgraph-cli@latest sysinfo` or package info, platform, Node, package-manager versions |

Example placeholder enforced by the template:

```typescript
import { StateGraph, Annotation } from "@langchain/langgraph";

const graph = new StateGraph(
  Annotation.Root({ messages: Annotation<string[]> }),
)
  .addNode("node", (state) => {
    throw new Error("Invalid code");
    return { messages: [...state.messages, "Hello, world!"] };
  })
  .compile();

console.log(await graph.invoke({ messages: ["Hello, world!"] }));
```

Blank-issue policy and contact links (`config.yml`):

```yaml
blank_issues_enabled: false
version: 2.1
contact_links:
  - name: Documentation
    url: https://github.com/langchain-ai/docs/issues/new?template=langchain.yml
    about: Report an issue related to the LangChain documentation
  - name: LangChain Forum
    url: https://forum.langchain.com/
    about: General community discussions and support
```

Privileged path (`privileged.yml`): `name: 🔒 Privileged`, free-form `id: content` / `label: Issue Content` textarea gated by required checkbox `I am a LangGraph.js maintainer, or was asked directly by a LangGraph.js maintainer to create an issue here.`

## Shared action: setup-and-build
Covers `.github/actions/setup-and-build/action.yml`.

```yaml
name: "Setup and Build"
description: "Checkout, install pnpm/node, install deps, and restore or create build artifacts"
inputs:
  node-version:
    description: "Node.js version to use"
    required: false
    default: "22.14.0"
  artifact-name:
    description: "Name of the build artifact to download (skips build if provided)"
    required: false
    default: ""
runs:
  using: "composite"
  steps:
    - name: Install pnpm
      uses: pnpm/action-setup@v4
    - name: Use Node.js ${{ inputs.node-version }}
      uses: actions/setup-node@v6
      with:
        node-version: ${{ inputs.node-version }}
        cache: "pnpm"
    - name: Install dependencies
      run: pnpm install --frozen-lockfile
      shell: bash
    - name: Download build artifacts
      if: inputs.artifact-name != ''
      uses: actions/download-artifact@v4
      with:
        name: ${{ inputs.artifact-name }}
    - name: Extract build artifacts
      if: inputs.artifact-name != ''
      run: tar -xzf build-artifacts.tar.gz
      shell: bash
    - name: Build dependencies
      if: inputs.artifact-name == ''
      run: pnpm build
      shell: bash
```

Behavior: when `artifact-name` is empty it builds; when set it downloads and extracts `build-artifacts.tar.gz` instead of building (`.github/actions/setup-and-build/action.yml:15-41`).

## Dependabot config
Covers `.github/dependabot.yml`.

| `package-ecosystem` | `directory` / `directories` | `schedule.interval` |
|---|---|---|
| `npm` | `/` | `monthly` |
| `github-actions` | `/` | `monthly` |
| `docker` | `/`, `/internal/environment_tests`, `/libs/checkpoint-mongodb`, `/libs/checkpoint-postgres`, `/libs/checkpoint-redis` | `monthly` |

npm group patterns (verbatim):

```yaml
groups:
  langchain: ["@langchain/*", "langchain", "langsmith"]
  angular: ["@angular/*", "@analogjs/*", "vitest-browser-angular"]
  svelte: ["svelte", "@sveltejs/*", "vitest-browser-svelte"]
  vue: ["vue", "rxjs", "@vitejs/plugin-vue", "@vitejs/plugin-vue-jsx", "vitest-browser-vue"]
  react: ["react", "react-dom", "@types/react", "@types/react-dom", "@testing-library/*", "@vitejs/plugin-react", "vitest-browser-react"]
  vite-vitest: ["vite", "vite-*", "vitest", "vitest-*", "@vitest/*", "rollup", "esbuild", "esbuild-*", "turbo"]
  typescript-eslint: ["typescript", "@typescript-eslint/*", "@tsconfig/*", "eslint", "eslint-*", "prettier"]
  database: ["mongodb", "pg", "postgres", "redis", "better-sqlite3", "testcontainers", "@testcontainers/*"]
  hono: ["hono", "@hono/*"]
  zod: ["zod", "zod-to-json-schema", "@standard-schema/spec"]
  openai: ["openai", "@xenova/transformers", "scrapybara"]
  cli-tools: ["commander", "@commander-js/extra-typings", "@clack/prompts", "yargs", "picocolors"]
  types: ["@types/*"]
  minor-and-patch: ["*"]  # update-types: minor, patch
  major: ["*"]            # update-types: major
```

`github-actions` and `docker` ecosystems only define `minor-and-patch` (`minor`+`patch`) and `major` groups (`.github/dependabot.yml:365-399`).

## Pull-request template
Covers `.github/pull_request_template.md`.

Verbatim body (excluding HTML comment guidance to read `CONTRIBUTING.md` and describe the change):

```markdown
<!-- Remove if not applicable -->

Fixes # (issue)
```

## CI pipeline
Covers `.github/workflows/ci.yml`.

Triggers and guards:

```yaml
on:
  push:
    branches: ["main"]
  pull_request:
  workflow_dispatch:
permissions:
  contents: read
concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true
env:
  NODE_VERSION: "22.14.0"
```

Stage 1 (parallel): `lint` (`pnpm lint`), `format` (`pnpm format:check`), `build` (`pnpm build`) — each checks out, sets up pnpm + Node `22.14.0` with pnpm cache, and runs `pnpm install --frozen-lockfile` first (`.github/workflows/ci.yml:455-514`).

Build publishing:

```yaml
- name: Create build archive
  run: tar -czf build-artifacts.tar.gz libs/*/dist libs/*/.turbo .turbo 2>/dev/null || tar -czf build-artifacts.tar.gz libs/*/dist
- name: Publish to pkg.pr.new
  if: ${{ github.event_name == 'pull_request' }}
  run: pnpm dlx pkg-pr-new publish './libs/*'
  continue-on-error: true
- name: Upload build artifacts
  uses: actions/upload-artifact@v4
  with:
    name: build-artifacts
    path: build-artifacts.tar.gz
    retention-days: 1
```

Stage 2 (all `needs: [lint, format, build]`):

| Job | Runner / matrix | Command |
|---|---|---|
| `test` (Unit Tests) | `ubuntu-latest` Node `22.x, 24.x, 26.x` + `windows-latest`/`macos-latest` on `22.x`; `PUPPETEER_SKIP_DOWNLOAD: "true"`, `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD: "true"` | `pnpm -r --if-present --filter='!@langchain/react' --filter='!@langchain/angular' --filter='!@langchain/vue' --filter='!@langchain/svelte' run test` |
| `browser-tests` | reusable `./.github/workflows/test-browser.yml` with `artifact-name: build-artifacts` | per-framework jobs (see below) |
| `environment-tests` | reusable `./.github/workflows/test-exports.yml` with `artifact-name: build-artifacts` | Docker export checks (see below) |

Browser SDK packages are excluded from `test` because they run in the dedicated job to avoid Chrome connection timeouts (`.github/workflows/ci.yml:568-573`).

## Dependabot auto-merge guard
Covers `.github/workflows/dependabot-auto-merge.yml`.

Gate:

```yaml
"on":
  pull_request_target:
    types: [opened, reopened, synchronize, ready_for_review]
permissions:
  contents: write
  pull-requests: write
if: >-
  github.repository == 'langchain-ai/langgraphjs' &&
  github.event.pull_request.user.login == 'dependabot[bot]' &&
  github.event.pull_request.head.repo.full_name == github.repository &&
  github.event.pull_request.draft == false
```

Risk rules (`Classify update risk` bash step): `allow` on `version-update:semver-patch`, `version-update:semver-minor`, `indirect` dependency type, `github-actions` ecosystem, and `minor-and-patch` group; `deny` on `semver-major`, `maintainer-changes == true`, direct production deps in runtime directory `/`, any sensitive package term match (`auth`, `cert`, `crypt`, `docker`, `dompurify`, `esbuild`, `express`, `fastify`, `grpc`, `hono`, `jose`, `jwt`, `langchain`, `langgraph`, `langsmith`, `mongodb`, `oauth`, `openid`, `oxfmt`, `oxlint`, `pg`, `postgres`, `protobuf`, `redis`, `rollup`, `semver`, `sqlite`, `ssl`, `swc`, `testcontainers`, `tls`, `tsx`, `typescript`, `vite`, `vitest`, `webpack`, `ws`, `zod`), diffs over 40 files, sensitive infra files (`.github/actions/*`, `CODEOWNERS`, `dependabot.yml`, Docker/compose, argocd/helm/kubernetes patterns), deployment workflows (`deploy*`, `release*`, `sync_*`, `wait_*`, `update_*`), or non-`github-actions` updates touching `.github/workflows/*`; any `deny` forces `safe=false` (`.github/workflows/dependabot-auto-merge.yml:636-801`).

On `safe == 'true'` it approves as `github-actions[bot]` if not already approved (`Auto-approved guarded Dependabot update.`) and runs `gh pr merge --auto --squash`; otherwise it prints the skip reasons (`.github/workflows/dependabot-auto-merge.yml:803-832`).

## Docs deploy, PR lint, release
Covers `.github/workflows/deploy_docs.yml`, `.github/workflows/pr_lint.yml`, `.github/workflows/release.yml`.

Docs (`Deploy Docs Redirects`): on `push: main` + `workflow_dispatch`, `pages: write`/`id-token: write`, `concurrency: group: "pages"`; checks out with `fetch-depth: 0`, Python `3.12` + `uv` + `docs/docs-requirements.txt` (+ private `mkdocs-material-insiders` for internal PRs with `MKDOCS_GITHUB_TOKEN`), pnpm + Node `22.x`, `pnpm build`, `make build-docs` in `docs/`, then configure/upload/deploy Pages from `./docs/site/` only on `refs/heads/main` (`.github/workflows/deploy_docs.yml:840-915`).

PR title (`PR Title Lint`, `pull_request: [opened, edited, synchronize]`): rejects empty-scope titles matching `^[a-z]+\(\)[!]?:` and validates Conventional Commits via `amannn/action-semantic-pull-request@v6` with `types: feat, fix, docs, style, refactor, perf, test, build, ci, chore, revert, release, hotfix`, package/framework scopes (`langgraph`, `langgraph-api`, `langgraph-cli`, `langgraph-ui`, `langgraph-cua`, `langgraph-supervisor`, `langgraph-swarm`, `langgraph-sdk`, `langgraph-checkpoint*`, `create-langgraph`, `checkpoint`, `sdk`, `core`, `api`, `cli`, `ui`, `cua`, `supervisor`, `swarm`, `angular`, `react`, `svelte`, `vue`, `docs`, `examples`, `internal`, `infra`, `deps`, `deps-dev`), `requireScope: false`, `disallowScopes: release, [A-Z]+`, `ignoreLabels: ignore-lint-pr-title` (`.github/workflows/pr_lint.yml:932-1007`).

Release: on `push: main` + `workflow_dispatch`, `changesets/action@v2.1.2` with `publish-script: pnpm release`, `version-script: pnpm changeset version`, `commit-message`/`pr-title: "chore: version packages"`, Node `24.x`, `registry-url: "https://registry.npmjs.org"`, `NPM_CONFIG_PROVENANCE: true` (`.github/workflows/release.yml:1012-1070`).

## Browser and export test matrices
Covers `.github/workflows/test-browser.yml`, `.github/workflows/test-exports.yml`.

Both are `workflow_call` (required `artifact-name` string input) plus `workflow_dispatch` (build from scratch), `permissions: contents: read`, with per-workflow concurrency groups (`browser-…`, `exports-…`, `cancel-in-progress: true`) (`.github/workflows/test-browser.yml:1077-1093`, `.github/workflows/test-exports.yml:1200-1216`).

`test-browser.yml` change detection (`dorny/paths-filter@v4.0.3`):

| Output | Filter |
|---|---|
| `sdk` | `libs/sdk/**` excluding `libs/sdk-*/**` |
| `sdk-react` | `libs/sdk-react/**` |
| `sdk-angular` | `libs/sdk-angular/**` |
| `sdk-vue` | `libs/sdk-vue/**` |
| `sdk-svelte` | `libs/sdk-svelte/**` |
| `workflow` | `.github/workflows/test-browser.yml` |

Each framework job (`sdk-react`, `sdk-angular`, `sdk-vue`, `sdk-svelte`) runs when `workflow_dispatch`, `workflow == true`, `sdk == true`, or its own flag is `true`, then checks out, reuses `./.github/actions/setup-and-build` with `inputs.artifact-name`, and runs e.g. `pnpm --filter @langchain/react run test` (`.github/workflows/test-browser.yml:1130-1193`).

`test-exports.yml` runs seven parallel jobs, each restoring the build via `setup-and-build` then invoking one Docker Compose service in `internal/environment_tests/docker-compose.yml`:

| Job | Command |
|---|---|
| `exports-esbuild` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-esbuild` |
| `exports-esm` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-esm` |
| `exports-cjs` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-cjs` |
| `exports-cf` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-cf` |
| `exports-vercel` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-vercel` |
| `exports-vite` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-vite` |
| `exports-tsc` | `docker compose -f internal/environment_tests/docker-compose.yml run test-exports-tsc` |

**Covers:** `.github/ISSUE_TEMPLATE/bug-report.yml`, `.github/ISSUE_TEMPLATE/config.yml`, `.github/ISSUE_TEMPLATE/privileged.yml`, `.github/actions/setup-and-build/action.yml`, `.github/dependabot.yml`, `.github/pull_request_template.md`, `.github/workflows/ci.yml`, `.github/workflows/dependabot-auto-merge.yml`, `.github/workflows/deploy_docs.yml`, `.github/workflows/pr_lint.yml`, `.github/workflows/release.yml`, `.github/workflows/test-browser.yml`, `.github/workflows/test-exports.yml`
