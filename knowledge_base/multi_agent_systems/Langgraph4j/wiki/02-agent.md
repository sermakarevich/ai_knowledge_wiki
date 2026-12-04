[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# .agent
**In one sentence:** The `.agent` directory is agent-automation configuration holding IDE/agent settings, reusable documentation/release skills, and filed feature specifications for docs, DSL/visualizer, Javelit, checkpoint savers, and Studio web UI work.
## Key points
- `.agent/settings.json` declares an (empty) `mcpServers` object, i.e. no MCP servers are configured (`.agent/settings.json:9-13`).
- `skills/alm-processing` encodes the git-flow release procedure (`release start`, `mvn versions:set`, `release finish`, changelog hotfix) with a user-confirmation gate (`.agent/skills/alm-processing/SKILL.md:26-59`).
- `skills/docs-springai` scopes documentation work to `spring-ai/spring-ai-core`, `spring-ai/spring-ai-agent`, and `spring-ai/README.md`, verified against `pom.xml` artifacts `langgraph4j-spring-ai` and `langgraph4j-springai-agentexecutor` (`.agent/skills/docs-springai/SKILL.md:72-122`).
- `skills/make_readme` mandates a README shape with Getting started, Introduction, Core Features & Benefits, Core Concepts Explained, Project Structure, Installation, A Simple Example, and References (`.agent/skills/make_readme/SKILL.md:230-240`).
- `specs/docs/F001–F006` file documentation tasks: version report (`whats-new-v1.9.md`), cancellation guide, hooks guide, `GraphInterruptException` handling, Postgres saver docs (`README.md`/`SAVER_V1.md`/`SAVER_V2.md`), and custom `NodeOutput` emit feature (`.agent/specs/docs/F001_LG4J_DOCS.md:244-260`, `.agent/specs/docs/F005_LG4J_DOCS.md:343-358`, `.agent/specs/docs/F006_LG4J_DOCS.md:364-376`).
- `specs/dsl/F001–F011` specify a JSON DSL via `CompiledGraph.toJSON()` (with `type`, `version`, `nodes`, `edges`, `subgraphs`), its JSON Schema draft 2020-12, and an iterative React 19 + React Flow test-scope visualizer decomposition into `lg4j-dsl-view` / `lg4j-workbench` / `lg4j-executor` / `lg4j-result` web components (`.agent/specs/dsl/F001_LG4J_DSL.md:404-419`, `.agent/specs/dsl/F002_LG4J_DSL.md:432-440`, `.agent/specs/dsl/F009_LG4J_DSL.md:584-619`, `.agent/specs/dsl/F010_LG4J_DSL.md:648-690`).
- `specs/saver/F001–F009` specify aligning Postgres/Oracle/CockroachDB/MySQL savers with SQL resources (`db/migration/v1.0__init`, `db/v1.0__commands.sql`) and with SQLite saver V2 (`V2.0__init.sql`, `V2.0__commands.sql`, `Abstract*Saver[V2]`, `PostgresSaverV2`) (`.agent/specs/saver/F001_LG4J_POSTGRES_SAVER.md:824-836`, `.agent/specs/saver/F003_LG4J_POSTGRES_SAVER.md:865-872`, `.agent/specs/saver/F004_LG4J_POSTGRES_SAVER.md:886-895`).
- `specs/studio/F001–F009` plus `react-flow-degre-integration.js` specify Studio `studio/webui` changes: remove Tailwindcss/DaisyUI (`twlit.js`), fix `lg4j-graph` fit/expand, togglable result panel, CSS-variable font sizing, JSDoc/`types.js`, dagre (`@dagrejs/dagre`) layout, `LayoutToggleButton` with `sessionStorage`, `conditional`/`parallel` edge types, and `__INTERRUPTED__` red-border highlight (`.agent/specs/studio/F001_LG4J_STUDIO.md:1006-1014`, `.agent/specs/studio/F006_LG4J_STUDIO.md:1128-1141`, `.agent/specs/studio/F007_LG4J_STUDIO.md:1150-1162`, `.agent/specs/studio/F009_LG4J_STUDIO.md:1190-1198`).
---
## Settings
Agent/IDE settings live in a single JSON file:
```json
{
  "mcpServers": {

  }
}
```
`.agent/settings.json:9-13` — empty map means no MCP servers registered.

**Covers:** `.agent/settings.json`
## Skills
Three reusable agent skills, each declared by `SKILL.md` front matter with `name` and `description`:

| Skill | `name` | `description` |
|---|---|---|
| `skills/alm-processing` | `alm-processing` | `Use this to perform operations on the langgraph4j project.  1) create a new project release 2) move to next dev release` (`.agent/skills/alm-processing/SKILL.md:20-21`) |
| `skills/docs-springai` | `docs-springai` | `Refine, align, and maintain technical documentation for the LangGraph4j Spring AI modules spring-ai/spring-ai-core and spring-ai/spring-ai-agent, ...` (`.agent/skills/docs-springai/SKILL.md:64-67`) |
| `skills/make_readme` | `make_readme` | `create or update a meaningful readme` (`.agent/skills/make_readme/SKILL.md:216-218`) |

### alm-processing
Git-flow release workflow verbatim (`.agent/skills/alm-processing/SKILL.md:29-59`):
1. `git flow release start "<version>"` from `develop` creates `release\<version>`.
2. `mvn versions:set -DnewVersion=<version>`, then `mvn version:commit` to confirm `pom.xml` changes.
3. `git add . ; git commit -m'build: bump to next version <version>'`.
4. Pause and ask the user when ready to close the release.
5. `git flow release finish "<version>" -m"new release <version>"` merges to `main` and `develop`.
6. Changelog hotfix: `git flow hotfix start changelog`, `git-changelog-command-line -of CHANGELOG.md`, `git commit -m'docs: update changelog' -a`, `git flow hotfix finish changelog -n -m"changelog hotfix merge"`.

### docs-springai
Workflow steps (`.agent/skills/docs-springai/SKILL.md:104-141`): inspect README + site markdown + `pom.xml` (artifact ids, Java level); verify examples against code (class/package/builder/state-key names, prefer test-derived examples); keep narratives split — `spring-ai-core` = streaming chat generation, tool service support, state/message serialization; `spring-ai-agent` = ReAct agent executor, graph construction, tool callbacks, chat model config, Studio integration; keep artifact ids exact (`langgraph4j-spring-ai`, `langgraph4j-springai-agentexecutor`); update `spring-ai/README.md` as navigation hub; validate headings, links, fenced blocks, relative paths and stale terms (`[None](None)`, old artifact ids).
Writing standards (`.agent/skills/docs-springai/SKILL.md:143-157`): Java-developer prose, module purpose + Maven dependency first, short sections with compilable-in-spirit examples, fixed spellings `LangGraph4j` / `Spring AI` / `ReAct` / `ChatModel` / `ChatClient` / `ToolCallback`, no emojis, no invented flags/coordinates.

### make_readme
Required README sections (`.agent/skills/make_readme/SKILL.md:230-240`): Getting started, Introduction, Core Features & Benefits, Core Concepts Explained, Project Structure, Installation, A Simple Example, References.

**Covers:** `.agent/skills/alm-processing/SKILL.md`, `.agent/skills/docs-springai/SKILL.md`, `.agent/skills/make_readme/SKILL.md`
## Specs — docs (F001–F006)
| Spec | Task | Target file(s) |
|---|---|---|
| F001 report project update | Report changes for tag `v1.9-beta1` in existing draft | `src/site/mkdocs/whats-new-v1.9.md` (`.agent/specs/docs/F001_LG4J_DOCS.md:251-259`) |
| F002 cancellation guide | Explain cancellation via AsyncGenerator, snippets from `Cancellationest.java` | `src/site/mkdocs/core/cancellation.md` (`.agent/specs/docs/F002_LG4J_DOCS.md:269-277`) |
| F003 hooks guide | Document Before/After/Wrap hooks, global vs by-Id, LIFO/FIFO ordering, from `testNestedNodeWrapHooks` / `testNestedNodeAndEdgeWrapHooks`, `NodeHook.java`, `EdgeHook.java`, `StateGraph.java` | new hooks doc (`.agent/specs/docs/F003_LG4J_DOCS.md:287-306`) |
| F004 interrupt via exception | Document `GraphInterruptException` (resumable, not error), `Emitter.accept(...)` → `InterruptionMetadata` in `CompiledGraph.java`, with `NodeAction`/`AsyncNodeAction` snippets | `src/site/mkdocs/core/core-library.md` § `### Use the GraphInterruptException` (`.agent/specs/docs/F004_LG4J_DOCS.md:316-335`) |
| F005 Postgres saver docs | Three-file layout: `README.md` (V1/V2 overview → `SAVER_V1.md`/`SAVER_V2.md`), `SAVER_V1.md` + `SAVER_V2.md` (mermaid from `db/migration/v1.0__init.sql` / `v2.0__init.sql`, design decisions, builder snippets) for `PostgresSaver` | `langgraph4j-postgres-saver` docs (`.agent/specs/docs/F005_LG4J_DOCS.md:345-358`) |
| F006 custom NodeOutput | Document emit-custom-output (issue #427/#402, merge `0700f18c1643806ede1869b1ed4d1ecd01c4c4f7`), streaming via `graph.stream` | new `src/site/mkdocs/core/emit-custom-output.md` + `whats-new-v1.9.md` announcement (`.agent/specs/docs/F006_LG4J_DOCS.md:368-376`) |

Hook ordering verbatim (`.agent/specs/docs/F003_LG4J_DOCS.md:302-306`): Before = LIFO, After = LIFO, Wrap = FIFO; hooks attach globally or by node/edge Id, multiples allowed.

**Covers:** `.agent/specs/docs/F001_LG4J_DOCS.md`–`F006_LG4J_DOCS.md`
## Specs — DSL (F001–F011)
- F001 custom DSL (`.agent/specs/dsl/F001_LG4J_DSL.md:404-422`): reuse `CompiledGraph.reduce(Reducer<State,Output>)` (`BiFunction<Nodes<State>,Edges<State>,Output>`) consuming `DiagramGenerator`/`MermaidGenerator`/`PlantUMLGenerator` infrastructure; add `CompiledGraph.toJSON()` returning React Flow-consumable JSON with `type`, `version`, `nodes` (`id`, `type`, `data`, `position`), `edges` (conditional labels), `subgraphs` (group nodes with `parentId`/`extent`); tests via `./mvnw -pl langgraph4j-core -Dtest=StateGraphRepresentationTest test`.
- F002 schema (`.agent/specs/dsl/F002_LG4J_DSL.md:432-440`): write JSON Schema draft 2020-12 to `langgraph4j-core/src/test/resources/langgraph4j-dsl.schema.json` constraining `toJSON()` output (root metadata, node/edge fields, `type`/`kind` values, positions, parent-child relations) plus regression test.
- F003 visualizer SPA (`.agent/specs/dsl/F003_LG4J_DSL.md:449-468`): React 19 + React Flow SPA + Spring Boot; first page loads DSL JSON and renders via React Flow; backend endpoint returns `CompiledGraph.toJSON()`; generated under `langgraph4j-core/src/test/java` package `org.bsc.langgraph4j.dsl` as `LangGraphDslVisualizerApplication` (`/` serves UI, `/api/graph` sample with nested subgraph); deps/tests `LangGraphDslVisualizerApplicationTest`.
- F004 circle/subgraph (`.agent/specs/dsl/F004_LG4J_DSL.md:478-488`): `__START__`/`__END__` as circles; subgraph as resizable/collapsible box (`NodeResizer`); parent→subgraph edges rerouted to subgraph `__START__`, subgraph `__END__`→parent; in-subgraph moves bounded.
- F005 handles/layout/persistence (`.agent/specs/dsl/F005_LG4J_DSL.md:506-514`): `__START__`/`__END__` handles only top (target) + bottom (source); automatic top-to-bottom grouped layout with root/subgraph gaps; `savedPositionsRef` cache preserves manual moves across rerenders/collapse.
- F006 web-component split (`.agent/specs/dsl/F006_LG4J_DSL.md:524-536`): extract `SPA_HTML` from `LangGraphDslVisualizerApplication.java` into `langgraph4j-core/src/test/resources/static/index.html` + `dsl-view.js` defining vanilla `LG4JDSLViewElement`; backend keeps only `/api/graph`.
- F007 event contract (`.agent/specs/dsl/F007_LG4J_DSL.md:548-554`): `LG4JDSLViewElement` renders on `CustomEvent` named `graph` with DSL string in `detail`; `index.html` fetches `/api/graph` on `DOMContentLoaded` and dispatches `graph`.
- F008 active-node highlight (`.agent/specs/dsl/F008_LG4J_DSL.md:562-571`): on `CustomEvent` named `graph-active` with `detail.node`, add `active-node` class (blue border/shadow + top-right spinner); test page gains left read-only DSL panel + node input + Highlight button dispatching `CustomEvent('graph-active', { detail: { node } })`.
- F009 workbench/executor (`.agent/specs/dsl/F009_LG4J_DSL.md:586-619`): new `lg4j-workbench.js` (`lg4j-workbench` parent, templates/slots layout) + `lg4j-executor.js` (`lg4j-executor` fetches backend, dispatches `graph` and `graph-acive` [sic] with `bubbles: true`, `composed: true`); `index.html` body becomes `<lg4j-workbench><lg4j-dsl-view slot="graph"></lg4j-graph><lg4j-executor slot="executor"></lg4j-executor></lg4j-workbench>` in side-by-side graph|executor layout; workbench forwards to graph child (accepts misspelled `graph-acive` alias).
- F010 result split (`.agent/specs/dsl/F010_LG4J_DSL.md:650-690`): split `lg4j-executor-test` into `lg4j-executor.js` (`graph` + `graph-acive` dispatch) and `lg4j-result.js` (read-only DSL panel listening for routed `graph`); `index.html` becomes workbench with `lg4j-dsl-view slot="graph"`, `lg4j-result slot="result"`, `lg4j-executor slot="executor"` in graph-left / result-over-executor-right layout; workbench routes `graph` to graph+result, active-node events to graph; verified with `./mvnw -pl langgraph4j-dsl -Dtest=LangGraphDslVisualizerApplicationTest test`.
- F011 layout gaps (`.agent/specs/dsl/F011_LG4J_DSL.md:698-703`): minimum `N`-pixel separation between all nodes/subgraphs, configurable via `node-gap` attribute default `100`; top-to-bottom flow with subgraphs alternating right/left.

**Covers:** `.agent/specs/dsl/F001_LG4J_DSL.md`–`F011_LG4J_DSL.md`
## Specs — Javelit (F001–F004)
| Spec | Component / file | Requirement |
|---|---|---|
| F001 selectable table | `javelit/.../DataTable.register.html.mustache` | `JtDataTable` single/multi row selection with highlight + actions (`.agent/specs/javelit/F001_LG4J_JAVELIT.md:719-724`) |
| F002 scrollable table | `JtDataTable.java` + `DataTable.register.html.mustache` | `JtDataTable` scrollable with height property; vertical scrollbar when rows overflow viewport (`.agent/specs/javelit/F002_LG4J_JAVELIT.md:741-746`) |
| F003 `JtFilePicker` | `src/main/java/org/bsc/javelit/JtFilePicker.java`, `JtFilePicker.register.html.mustache`, `JtFilePicker.render.html.mustache`, `src/test/java/JtFilePickerApp.java`; `Builder` gains `disabled`, result is `java.nio.file.Path` | Single file-or-directory picker (`.agent/specs/javelit/F003_LG4J_JAVELIT.md:763-772`) |
| F004 `JtJsonEditor` | `src/main/java/org/bsc/javelit/JtJsonEditor.java`, `JtJsonEditor.register.html.mustache`, `JtJsonEditor.render.html.mustache`, `src/test/java/JtJsonEditorApp.java`; Lit + Jedison (+ theme CSS in-component, no Bootstrap/Tailwind); Java side accepts JSON string + schema, returns edited JSON string; `Builder` gains `disabled` | JSON editor with modern in-component CSS (`.agent/specs/javelit/F004_LG4J_JAVELIT.md:789-815`) |

**Covers:** `.agent/specs/javelit/F001_LG4J_JAVELIT.md`–`F004_LG4J_JAVELIT.md`
## Specs — savers (F001–F009)
| Spec | Module | Change |
|---|---|---|
| F001 Postgres base + resources | `langgraph4j-postgres-saver` | New `AbstractPostgresSaver` base; move hardcoded SQL to `db/migration/v1.0__init` + `db/v1.0__commands.sql` unchanged, guided by `langgraph4j-mysql-saver` (`.agent/specs/saver/F001_LG4J_POSTGRES_SAVER.md:825-836`) |
| F002 Oracle base + resources | `langgraph4j-oracle-saver` | New `AbstractOracleSaver` base; same resource extraction, guided by mysql saver (`.agent/specs/saver/F002_LG4J_ORACLE_SAVER.md:845-856`) |
| F003 Postgres V2 | `langgraph4j-postgres-saver` | Port `db/migration/V2.0__init.sql` + `db/V2.0__commands.sql` from sqlite saver to Postgres syntax; add `PostgresSaverV2` aligned with `SQLiteSaverV2` + `PostgresSaverV2Test` (`.agent/specs/saver/F003_LG4J_POSTGRES_SAVER.md:870-872`) |
| F004 Postgres V2 dashboard/tags | `langgraph4j-postgres-saver` | Add `sqlSelectTag`, `sqlSelectAllThreads`, `sqlSelectAllTags` to `db/v2.0__commands.sql` from sqlite; add `AbstractPostgresSaverV2` (+ `PostgresSaverV2 extends` it) and `AbstractPostgresSaverV2Dashboard` from sqlite counterparts; add `JtPostgresSaverDashboardApp` test app (`.agent/specs/saver/F004_LG4J_POSTGRES_SAVER.md:886-895`) |
| F005 MySQL V2 SQL | `langgraph4j-mysql-saver` | Convert sqlite `db/v2.0__init.sql` + `db/v2.0__commands.sql` to MySQL DDL/commands, keep comments (`.agent/specs/saver/F005_LG4J_MYSQL_SAVER.md:909-914`) |
| F006 MySQL docs | `langgraph4j-mysql-saver` | Update `README.md`, add `SAVER_V1.md` + `SAVER_V2.md` from sqlite saver (`.agent/specs/saver/F006_LG4J_MYSQL_SAVER.md:924-925`) |
| F007 Oracle V2 SQL | `langgraph4j-oracle-saver` | Convert sqlite `db/v2.0__init.sql` + `db/v2.0__commands.sql` to Oracle DDL/commands, keep comments (`.agent/specs/saver/F007_LG4J_ORACLE_SAVER.md:939-944`) |
| F008 Oracle docs + site wiring | `langgraph4j-oracle-saver` | Update `README.md`, add `SAVER_V1.md`/`SAVER_V2.md`; add `Checkpoint saver:` entry in `mkdocs.yml`, copy commands in `site-run.sh` and `.github/workflows/deploy-site.yml` to `target/mkdocs/core/*` (`.agent/specs/saver/F008_LG4J_ORACLE_SAVER.md:954-958`) |
| F009 CockroachDB base + resources | `langgraph4j-cockroachdb-saver` | New `AbstractCockroachDBSaver` base; move SQL to `db/migration/v1.0__init` + `db/v1.0__commands.sql`, guided by postgres saver (`.agent/specs/saver/F009_LG4J_COCKROACHDB_SAVER.md:970-978`) |

**Covers:** `.agent/specs/saver/F001_LG4J_POSTGRES_SAVER.md`–`F009_LG4J_COCKROACHDB_SAVER.md`
## Specs — Studio (F001–F009 + example)
Studio specs target `studio/webui` (Lit + React 18 + Parcel; components `lg4j-executor.js`, `lg4j-result.js`, `lg4j-workbench.js`) (`.agent/specs/studio/F001_LG4J_STUDIO.md:988-1002`):
- F001 remove Tailwind/DaisyUI (`.agent/specs/studio/F001_LG4J_STUDIO.md:1006-1014`): delete generated `twlit.js` stylesheet + Tailwind generator/config + tracked PostCSS config; replace utility classes with scoped plain CSS (workbench, executor form/buttons/modal, result tabs/panels, graph container, `app.css`); drop `data-theme`, package scripts/deps; simplified deploy; verified with `bun run parcel:build`.
- F002 graph fit (`.agent/specs/studio/F002_LG4J_STUDIO.md:1042-1045`): make React Flow `lg4j-graph` (`studio/webui/src/lg4j-graph.js`) fit workbench space instead of partial diagram.
- F003 togglable result (`.agent/specs/studio/F003_LG4J_STUDIO.md:1073-1074`): hamburger button hides/shows result panel; graph expands when hidden.
- F004 font configurability (`.agent/specs/studio/F004_LG4J_STUDIO.md:1104-1106`): `Title`/`result`/`executor` align font size to `graph` via CSS Custom Properties owned by `lg4j-workbench`.
- F005 JSDoc types (`.agent/specs/studio/F005_LG4J_STUDIO.md:1116-1120`): add TypeScript-compatible JSDoc to `lg4j-graph.js` modeled on `lg4j-graph-mermaid.js`; new complex types go in `studio/webui/src/types.js`.
- F006 dagre layout (`.agent/specs/studio/F006_LG4J_STUDIO.md:1138-1141`): install `@dagrejs/dagre`, replace custom React Flow layout in `lg4j-graph.js` per `react-flow-degre-integration.js` example, keep TS-compatible JSDoc.
- F007 layout toggle (`.agent/specs/studio/F007_LG4J_STUDIO.md:1152-1156`): new `LayoutToggleButton` extending React Flow `Controls` with saved/not-saved icon; toggled-on saves layout to `sessionStorage` and restores on load; toggled-off removes it so reload uses given representation.
- F008 edge types + labels (`.agent/specs/studio/F008_LG4J_STUDIO.md:1172-1180`): fix `[React Flow]: Edge type "conditional" not found` / `Edge type "parallel" not found` fallbacks by adding missing edge types; move edge labels closer to target node.
- F009 interruption highlight (`.agent/specs/studio/F009_LG4J_STUDIO.md:1190-1198`): in `onActive(event)`, when `event.detail.node == __INTERRUPTED__` highlight current working node with red border; clear on next `onActive` with valid node name.
- Example `react-flow-degre-integration.js` (`.agent/specs/studio/react-flow-degre-integration.js:1203-1313`): `dagre.graphlib.Graph`, `nodeWidth = 172`, `nodeHeight = 36`, `getLayoutedElements(nodes, edges, direction = 'TB')` with `rankdir`, center-to-top-left shift (`x - nodeWidth/2`, `y - nodeHeight/2`), `targetPosition` top/left, `sourcePosition` bottom/right, `onLayout('TB'|'LR')` buttons, `connectionLineType = ConnectionLineType.SmoothStep`, `fitView`.

**Covers:** `.agent/specs/studio/F001_LG4J_STUDIO.md`–`F009_LG4J_STUDIO.md`, `.agent/specs/studio/react-flow-degre-integration.js`

**Covers:** `.agent/settings.json`, `.agent/skills/`, `.agent/specs/docs/`, `.agent/specs/dsl/`, `.agent/specs/javelit/`, `.agent/specs/saver/`, `.agent/specs/studio/`
