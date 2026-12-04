> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Docs
**In one sentence:** The `docs/` component is the GraphAI VitePress website — site config, theme, guides/tutorials, generated agent catalog, Typedoc API reference, and runnable YAML examples.
## Key points
- `docs/` holds 186 source files spanning VitePress config/theme, guides, `agentDocs/`, `apiDoc/` + `apiDocMd/`, examples, and localized `ja/` pages (docs: chunk header).
- `docs/.vitepress/config.mts` defines the site as `title: "GraphAI - Declarative AI Workflow Engine"` served from `HOST_NAME = "https://graphai.info"`, with `lastUpdated: true`, `ignoreDeadLinks: true`, and `srcExclude` for redirect stubs and templates (docs/.vitepress/config.mts:4, docs/.vitepress/config.mts:10-14, docs/.vitepress/config.mts:38-53).
- `docs/.vitepress/helpers/generateSidebar.ts` builds the Agents/API sidebars by scanning `agentDocs`/`apiDocMd` directories with `generateSidebar(dirRelativePath, sidebarTitle)`, grouping subdirectories into collapsed categories plus an `Others` bucket for root files (docs/.vitepress/helpers/generateSidebar.ts:5, docs/.vitepress/helpers/generateSidebar.ts:10, docs/.vitepress/helpers/generateSidebar.ts:118-122).
- The theme in `docs/.vitepress/theme/index.mts` extends `DefaultTheme`, injects `HeroImage` into the `home-hero-image` slot, and registers the `CommunityArticles` component, whose loader fetches `zenn.dev/topics/graphai`, drops `EXCLUDE_ARTICLES`, and sorts by `publishedAt` (docs/.vitepress/theme/index.mts:6-13, docs/.vitepress/theme/components/CommunityArticles/article.data.mts:3-5, docs/.vitepress/theme/components/CommunityArticles/article.data.mts:52-68).
- `docs/guide/` carries the real content (`tutorial.md`, `inputs.md`, `Async.md`, `Streaming.md`, `Paper.md`) while root `Async.md`, `Streaming.md`, `Paper.md`, `inputs.md`, and `Tutorial.md` are 2-line redirect stubs, and `docs/NamedInputs.md` documents the array-inputs to named-inputs migration (docs/Async.md:1, docs/guide/Async.md:1, docs/NamedInputs.md:1-13).
- `docs/agentDocs/README.md` indexes every agent by category and each `docs/agentDocs/*/*.md` page repeats the same generated shape: `Package`, `Source`, `Description`, `Schema` (`inputs`/`output`), `Samples`, `Author`, `Repository`, `License` (docs/agentDocs/README.md:1-10, docs/agentDocs/array/arrayFlatAgent.md:1-30).
- `docs/package.json` names the site `@graphai/website` with scripts `dev: vitepress dev`, `build: vitepress build`, `preview: vitepress preview`, `deploy: yarn build && firebase deploy --only hosting`, deployed via `docs/firebase.json` (`public: ./.vitepress/dist`) under the `graphai-web` project in `docs/.firebaserc` (docs/package.json:15-19, docs/firebase.json:3, docs/.firebaserc:3).
---
## VitePress site configuration
Site metadata and navigation live in `docs/.vitepress/config.mts` (docs/.vitepress/config.mts:9-46):

```ts
const HOST_NAME = "https://graphai.info";

const agentsSidebar = generateAgentsSidebar();
const apiDocSidebar = generateApiDocSidebar();

export default defineConfig({
  title: "GraphAI - Declarative AI Workflow Engine",
  description: "GraphAI is an asynchronous data flow execution engine for building agentic applications using declarative data flow graphs.",
  lastUpdated: true,
  ignoreDeadLinks: true,
  titleTemplate: ":title - GraphAI",
  sitemap: {
    hostname: HOST_NAME,
  },
```

| Setting | Value |
|---|---|
| `title` | `"GraphAI - Declarative AI Workflow Engine"` (docs/.vitepress/config.mts:10) |
| `description` | `"GraphAI is an asynchronous data flow execution engine ..."` (docs/.vitepress/config.mts:11) |
| `titleTemplate` | `":title - GraphAI"` (docs/.vitepress/config.mts:14) |
| `sitemap.hostname` | `HOST_NAME` = `"https://graphai.info"` (docs/.vitepress/config.mts:4, docs/.vitepress/config.mts:15-17) |
| `lastUpdate` / `ignoreDeadLinks` | both `true` (docs/.vitepress/config.mts:12-13) |
| `themeConfig.siteTitle` / `logo` | `"GraphAI"` / `"/images/logo.png"` (docs/.vitepress/config.mts:56-57) |
| `themeConfig.nav` | `Guide` → `/guide/tutorial`, `Agents` → `agentsSidebar[0].items[0].items[0].link`, `API Docs` → `apiDocSidebar[0].items[0].items[0].link`, `Showcase` → `/showcase` (docs/.vitepress/config.mts:58-63) |
| `themeConfig.sidebar` | `/guide/` fixed Tutorial/Inputs/Async/Streaming/Papers list; `/agentDocs/` and `/apiDocMd/` from generators (docs/.vitepress/config.mts:64-89) |
| `themeConfig.editLink.pattern` | `"https://github.com/receptron/graphai/edit/main/docs/:path"` (docs/.vitepress/config.mts:91-94) |
| `themeConfig.search.provider` | `"local"` with `detailedView: true` (docs/.vitepress/config.mts:95-100) |
| `locales.ja` | `label: Japanese`, `lang: ja-JP`, `link: /ja/`, own Guide/Showcase nav and `/ja/guide/` sidebar (docs/.vitepress/config.mts:106-143) |

Excluded from the build source list (docs/.vitepress/config.mts:38-53):

```ts
srcExclude: [
  "./Async.md",
  "./Streaming.md",
  "./Paper.md",
  "./inputs.md",
  "./Tutorial.md",
  "./README.md",
  "./examples/tutorial/README.md",
  "./Tutorial.template.md",
  "./document_generation.md",
],
```

## Sidebar helper and theme
`docs/.vitepress/helpers/generateSidebar.ts` scans a docs directory at runtime (docs/.vitepress/helpers/generateSidebar.ts:10-29):

```ts
export const generateSidebar = (dirRelativePath: string, sidebarTitle: string) => {
  const targetDir = path.resolve(__dirname, `../../${dirRelativePath}`);
  const categories = new Map();
```

| Function | Parameter | Meaning |
|---|---|---|
| `generateTitleFromFilename` | `filename: string` | `basename` minus `.md` with `-`/`_` replaced by spaces (docs/.vitepress/helpers/generateSidebar.ts:5-8) |
| `generateSidebar` | `dirRelativePath: string` | subdirectory scanned under `docs/`, e.g. `"agentDocs"` (docs/.vitepress/helpers/generateSidebar.ts:10) |
| `generateSidebar` | `sidebarTitle: string` | top-level sidebar group label, e.g. `"Agents"` (docs/.vitepress/helpers/generateSidebar.ts:10) |

```ts
export const generateAgentsSidebar = () => {
  return generateSidebar("agentDocs", "Agents");
};

export const generateApiDocSidebar = () => {
  return generateSidebar("apiDocMd", "API Docs");
};
```

Subdirectories become collapsed categories (`collapsed: true`); root-level `.md` files become direct entries when no subdirectories exist, otherwise an `Others` collapsed group (docs/.vitepress/helpers/generateSidebar.ts:69-115). Files named `index.md` are skipped and dot-directories are ignored (docs/.vitepress/helpers/generateSidebar.ts:24-27).

Theme wiring in `docs/.vitepress/theme/index.mts` (docs/.vitepress/theme/index.mts:1-13):

```ts
import { h } from "vue";
import DefaultTheme from "vitepress/theme";
import "./custom.css";
import HeroImage from "./components/HeroImage.vue";
import CommunityArticles from "./components/CommunityArticles/CommunityArticles.vue";
export default {
  extends: DefaultTheme,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      "home-hero-image": () => h(HeroImage),
    });
  },
  enhanceApp({ app }) {
    app.component("CommunityArticles", CommunityArticles);
  },
};
```

`HeroImage.vue` renders a six-face rotating cube (`front`, `right`, `back`, `left`, `top`, `bottom`, each `/images/cube_face.png`) with `animation: rotate 25s linear infinite` (docs/.vitepress/theme/components/HeroImage.vue:1-20, docs/.vitepress/theme/components/HeroImage.vue:80-86). `custom.css` sets `--primary-color: #2a7a9a`, `--secondary-color: #7dcfff`, and the hero gradient/blur variables (docs/.vitepress/theme/custom.css:1-8). `CommunityArticles.vue` renders `data.articles` as external links (docs/.vitepress/theme/components/CommunityArticles/CommunityArticles.vue:1-8); the loader fetches the `graphai` topic on Zenn, filters `EXCLUDE_ARTICLES`, and sorts newest-first by `publishedAt` (docs/.vitepress/theme/components/CommunityArticles/article.data.mts:3-5, docs/.vitepress/theme/components/CommunityArticles/article.data.mts:52-68):

```ts
export default defineLoader({
  async load(): Promise<Data> {
    return {
      articles: await fetchZennTopicArticles("graphai"),
    };
  },
});
```

## Guides, redirects, and named inputs
`docs/guide/` holds the canonical pages; the same names at the docs root are 2-line stubs pointing at them (docs/Async.md:1, docs/Streaming.md:1, docs/Paper.md:1, docs/inputs.md:1, docs/Tutorial.md:1):

| Stub | Target |
|---|---|
| `docs/Async.md` | `./guide/Async.md` (docs/Async.md:1) |
| `docs/Streaming.md` | `./guide/Streaming.md` (docs/Streaming.md:1) |
| `docs/Paper.md` | `./guide/Paper.md` (docs/Paper.md:1) |
| `docs/inputs.md` | `./guide/inputs.md` (docs/inputs.md:1) |
| `docs/Tutorial.md` | `./guide/tutorial.md` (docs/Tutorial.md:1) |

`docs/guide/Async.md` opens with `# Async/Aways is Not All You Need` and shows sequential `await TaskA(); await TaskB()` as the motivating anti-pattern (docs/guide/Async.md:1-12); `docs/ja/guide/Async.md` is its Japanese translation starting `# Async/Awaitは万能ではない` (docs/ja/guide/Async.md:1-5). `docs/guide/inputs.md` defines the named-input/template data shapes (`array`+`item`/`items`, `text`, `data`, `buffer`, `message` with `role`/`content`, `file` with `file`/`dir`/`baseDir`/`path`) (docs/guide/inputs.md:5-45). `docs/index.md` is the `layout: home` hero with `name: "GraphAI"`, `text: "Declarative AI Workflow Engine"`, Tutorial/Agents actions, and four features (Declarative Data Flow, Advanced Control Flow, Modularity, built-in RAG) (docs/index.md:1-34). `docs/showcase/index.md` lists official projects (agents, utilities, web demo, Grapys GUI), community projects (visualizer), and embeds `<CommunityArticles />` (docs/showcase/index.md:1-24).

`docs/NamedInputs.md` migrates array inputs to named inputs (docs/NamedInputs.md:1-13):

```yaml
# Old
inputs:
  - :someNode.output
  - value: "some static value"
# New
inputs:
  data: :someNode.output
  staticValue: "some static value"
```

Multiple old entries collapse to one named array (`array: [:firstNode.output, :secondNode.output]`), and the `stringTemplateAgent` placeholder style changes from `${0}` to `${name}` with `inputs: { name: :name.value }` (docs/NamedInputs.md:26-38, docs/NamedInputs.md:44-58).

## Tutorial templates, runnable examples, and async samples
`docs/Tutorial.template.md` (English) and `docs/Tutorial.ja.template.md` (Japanese) are `${packages/samples/graph_data/openai/*.yaml}`-include templates expanded by `src/markdown.ts` into `docs/guide/tutorial.md` and `docs/ja/guide/tutorial.md` (docs/Tutorial.template.md:9-11, docs/guide/tutorial.md:9-15). The Hello World uses `openAIAgent` (`llm`) plus a console `output` node, installed via `npm i -g @receptron/graphai_cli` with `OPENAI_API_KEY=sk-...` and run as `graphai hello.yaml` (docs/Tutorial.template.md:20-32). Both templates then cover computed vs. static nodes, `loop`, `map`/`mapAgent`, chatbot-until-`/bye`, weather function-calling with nested graphs, dynamic graph generation via `metachat.yaml`, and in-memory RAG over Wikipedia chunks/embeddings/cosine similarity (docs/Tutorial.template.md:35-135).

Runnable copies live in `docs/examples/tutorial/` (docs/examples/tutorial/1-hello.yaml:1-15):

```yaml
version: 0.5
nodes:
  llm:
    agent: openAIAgent
    params:
      model: gpt-4o
    inputs:
      prompt: Explain ML's transformer in 100 words.
  output:
    agent: copyAgent
    console:
      after: true
```

| Example | Pattern |
|---|---|
| `1-hello.yaml` | `llm` (`openAIAgent`) → `output` (`copyAgent`, `console.after: true`) (docs/examples/tutorial/1-hello.yaml:1-15) |
| `2-loop.yaml` | `loop: { while: :fruits }` with `value`/`update` static nodes, `shiftAgent`, `stringTemplateAgent`, `pushAgent` reducer (docs/examples/tutorial/2-loop.yaml:1-15) |
| `3-mapping.yaml` | `mapAgent` over `rows: :fruits` with nested `prompt`/`llm`/`result` graph (docs/examples/tutorial/3-mapping.yaml:1-15) |
| `4-chatbot.yaml` | `loop: { while: :continue }`, `textInputAgent` (`message: "You:"`), `propertyFilterAgent` `/bye` check, message append/reduce loop (docs/examples/tutorial/4-chatbot.yaml:1-20) |
| `5-function-call.yaml` | 184-line weather function-calling graph (docs/examples/tutorial/5-function-call.yaml:1) |

`docs/async/common.ts` defines `sleep`, `PromiseResult` (`A`-`E` flags), `NodePromise`, and `FuncA`-`FuncF` with 50-150 ms sleeps and result merging (`{ D: true, ...a, ...b }`) (docs/async/common.ts:1-25). `docs/async/sample1.ts` shows nine answers (`Answer1`-`Answer9`) progressing from sequential `await` to `Promise.all` fan-out and a `computed(nodes, func)` helper, timed by `timer()` in `main()` (docs/async/sample1.ts:3-40, docs/async/sample1.ts:77-95).

## Agent catalog and API reference
`docs/agentDocs/README.md` is the category index (`input`, `data`, `llm`, `service`, `sleeper`, `embedding`, `string`, `array`, `matrix`, `test`, `graph`, `compare`, `image`, `fs`) linking e.g. `[textInputAgent](./input/textInputAgent.md)` (docs/agentDocs/README.md:1-10). Each agent page follows the generated shape; e.g. `arrayFlatAgent` declares `Package: @graphai/vanilla`, a `Source` link to `array_flat_agent.ts`, `Description: Array Flat Agent`, an `inputs` schema requiring `array` and an `output` with flattened `array`, plus `Samples` with `inputs`/`params` (`{"depth":2}`)/`result` (docs/agentDocs/array/arrayFlatAgent.md:1-30, docs/agentDocs/array/arrayFlatAgent.md:60-75):

```json
{
  "type": "object",
  "properties": {
    "array": { "type": "array", "description": "The array to be flattened" }
  },
  "required": ["array"]
}
```

`docs/apiDoc/` is the committed Typedoc HTML site (`index.html`, `modules.html`, `classes/`, `enums/`, `functions/`, `types/`, `variables/`, `assets/`) while `docs/apiDocMd/` is the parallel Markdown reference (`classes/GraphAI.md`, `type-aliases/`, `functions/`, `variables/`, `globals.md`) consumed by the `API Docs` sidebar (docs/apiDoc/index.html:1, docs/apiDocMd/globals.md:1, docs/.vitepress/config.mts:72-73). `docs/document_generation.md` records the pipeline: `yarn run doc` (Typedoc `apiDoc` and per-agent `agentDoc` from `AgentFunctionInfo`), `yarn run examplesDoc` (test GraphData → `GraphDataJSON.md`/`GraphDataYAML.md`), `npx agentdoc` (package `README.md` from `package.json`+`docs/*.md`+source, extensible via `GraphDataJSON.md`/`READMEBefore.md`/`READMEAfter.md`), `yarn run markdown` (template expansion), and `yarn run monoRepoAgentDoc` (collective `docs/agentDocs` via `src/monoRepoAgentDocs.ts`) (docs/document_generation.md:1-40, docs/document_generation.md:60-99).

## Operations, deployment, and localization
`docs/README_VITEPRESS.md` is the maintainer runbook: `yarn install`, `yarn dev` → `http://localhost:5174`, translation layout (`guide/example.md` ↔ `ja/guide/example.md` plus matching `config.mts` nav/sidebar entries), and `yarn deploy` after Firebase auth (docs/README_VITEPRESS.md:1-20, docs/README_VITEPRESS.md:30-60, docs/README_VITEPRESS.md:75-84):

```json
{
  "name": "@graphai/website",
  "scripts": {
    "dev": "vitepress dev",
    "build": "vitepress build",
    "preview": "vitepress preview",
    "deploy": "yarn build && firebase deploy --only hosting"
  },
  "devDependencies": {
    "vitepress": "^1.6.4"
  }
}
```

| Item | Value |
|---|---|
| Package | `name: @graphai/website`, `version: 0.0.1`, `license: MIT` (docs/package.json:2-5) |
| Scripts | `dev` / `build` / `preview` / `deploy` as above (docs/package.json:15-19) |
| Hosting dir | `public: ./.vitepress/dist` (docs/firebase.json:3) |
| Project | `default: graphai-web` (docs/.firebaserc:3) |
| Ignores | `node_modules`, `.vitepress/dist`, `.vitepress/cache`, `.vitepress/.temp`, `.env*` (docs/.gitignore:28-39, docs/.gitignore:46-56) |
| Favicon | `docs/public/favicon/site.webmanifest` (`maskable` 192/512 icons, `display: standalone`) (docs/public/favicon/site.webmanifest:1-21) |
| JA pages | `docs/ja/index.md`, `docs/ja/guide/tutorial.md` (493 lines), `docs/ja/guide/Async.md`, `docs/ja/guide/Streaming.md`, `docs/ja/showcase/index.md` (docs/ja/index.md:1, docs/ja/guide/tutorial.md:1) |

Chunk truncation note: the chunk cuts content (marked `... (truncated, N more characters)`) for 17 generated/reference files, so their full bodies are not grounded here and are not quoted above beyond their headers — `docs/agentDocs/compare/compareAgent.md`, `docs/apiDoc/assets/icons.js`, `docs/apiDoc/assets/main.js`, `docs/apiDoc/assets/style.css`, `docs/apiDoc/classes/GraphAI.html`, `docs/apiDoc/classes/TransactionLog.html`, `docs/apiDoc/classes/ValidationError.html`, `docs/apiDoc/enums/NodeState.html`, `docs/apiDoc/index.html`, `docs/apiDoc/modules.html`, `docs/apiDoc/types/AgentFunctionContext.html`, `docs/apiDoc/types/AgentFunctionInfo.html`, `docs/apiDoc/types/ComputedNodeData.html`, `docs/apiDocMd/README.md`, `docs/apiDocMd/classes/GraphAI.md`, `docs/guide/Paper.md`, `docs/guide/tutorial.md`.
**Covers:** `docs/.vitepress/`, `docs/guide/`, `docs/ja/`, `docs/agentDocs/`, `docs/apiDoc/`, `docs/apiDocMd/`, `docs/examples/tutorial/`, `docs/async/`, `docs/index.md`, `docs/showcase/index.md`, `docs/package.json`, `docs/firebase.json`, `docs/.firebaserc`, `docs/NamedInputs.md`, `docs/Tutorial.template.md`, `docs/document_generation.md`, `docs/README_VITEPRESS.md`
