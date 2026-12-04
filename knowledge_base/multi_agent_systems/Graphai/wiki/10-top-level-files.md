[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** Root-level ignore rules, formatter config, and entry docs define what stays out of version control, how code is formatted, what the `GraphAI` class API does, and how to set up, test, and contribute to the repo.
## Key points
- `.gitignore` excludes editor, log, dependency, env, and IDE artifacts including `node_modules`, `.env`, `.DS_Store`, `*.log`, and `.idea` (`.gitignore:6-10`).
- `.gitignore` excludes test/sample log outputs at `/tests/logs`, `/packages/graphai/tests/logs`, and `/packages/samples/src/logs` (`.gitignore:3-5`).
- `.prettierrc` sets a single formatter rule `"printWidth": 160` (`.prettierrc:2-4`).
- `APIDocument.md` documents the `GraphAI` class constructor `constructor(data: GraphData, callbackDictionary: AgentFunctionInfoDictionary)` with `data` and `callbackDictionary` parameters (`APIDocument.md:3-8`).
- `APIDocument.md` documents async execution via `run(): Promise<ResultDataDictionary<ResultData>>`, result/error accessors `results()` and `errors()`, plus `transactionLogs()` and `injectValue(nodeId: string, result: ResultData)` (`APIDocument.md:9-32`).
- `Collaboration.md` prescribes the setup chain Git + Node.js (>=20.x) + Yarn, `git clone git@github.com:receptron/graphai.git`, `yarn install`, `.env` with `OPENAI_API_KEY` (and `ANTHROPIC_API_KEY` for Claude), `yarn run build`, `yarn run test`, and the sample entry `cd packages/samples/` + `yarn run sample ./src/tools/home.ts` (`Collaboration.md:3-36`).
- `Collaboration.md` states contribution rules — run `yarn run format`, exclude `/lib` build files, base PRs on `main`, keep PRs small/focused with clear descriptions, follow ESLint/Prettier with no `any`, prefer `const` over `let`, minimize casting, no `--force` (use `merge`), and per-package vs root `package.json` dependency placement — alongside three core principles and pointers to external agent/tool/demo/GUI/template/IDE repos (`Collaboration.md:38-99`).
---
## `.gitignore`
Verbatim excerpt (`.gitignore:1-11`):
```
# emacs
*~
/tests/logs
/packages/graphai/tests/logs
/packages/samples/src/logs
node_modules
.env
.DS_Store
*.log
.idea
```

| Entry (`.gitignore`) | Ignores |
|---|---|
| `*~` (`.gitignore:2`) | Emacs backup files |
| `/tests/logs` (`.gitignore:3`) | Root test logs |
| `/packages/graphai/tests/logs` (`.gitignore:4`) | Core-package test logs |
| `/packages/samples/src/logs` (`.gitignore:5`) | Sample outputs under `src/logs` |
| `node_modules` (`.gitignore:6`) | Installed dependencies |
| `.env` (`.gitignore:7`) | Local secret/environment file |
| `.DS_Store` (`.gitignore:8`) | macOS Finder metadata |
| `*.log` (`.gitignore:9`) | Any log file |
| `.idea` (`.gitignore:10`) | JetBrains IDE settings |

## `.prettierrc`
Verbatim excerpt (`.prettierrc:1-4`):
```
{
  "printWidth": 160
}
```

| Flag | Value | Meaning (`.prettierrc:2-4`) |
|---|---|---|
| `printWidth` | `160` | Maximum line width before Prettier wraps |

## `APIDocument.md`: GraphAI class
Verbatim signatures and parameter names (`APIDocument.md:3-32`):
- `constructor(data: GraphData, callbackDictionary: AgentFunctionInfoDictionary)` (`APIDocument.md:3`):
  - `data: GraphData`: "The graph data including nodes and optional concurrency limit." (`APIDocument.md:6`)
  - `callbackDictionary: AgentFunctionInfoDictionary`: "A dictionary mapping agent IDs to their respective callback functions info to be used for all nodes." (`APIDocument.md:7`)
- `async run(): Promise<ResultDataDictionary<ResultData>>` — "Executes the graph asynchronously, starting with nodes that have no dependencies or whose dependencies have been met. The method continues to execute nodes as their dependencies are satisfied until all nodes have been executed or an error occurs." (`APIDocument.md:9-11`)
- `results(): ResultDataDictionary<ResultData>` — "Compiles and returns the results of all executed nodes in the graph." / "A dictionary mapping node IDs to their results. Only includes nodes that have completed execution and produced a result." (`APIDocument.md:14-17`)
- `errors(): Record<string, Error>` — "Compiles and returns the errors from all nodes that encountered an error during execution." / "A dictionary mapping node IDs to the errors they encountered. Only includes nodes that have executed and encountered an error. It does not include any errors which have been retried." (`APIDocument.md:19-22`)
- `transactionLogs(): Array<TransactionLog>` — "Retrieves all transaction logs recorded during the execution of the graph." / "An array of transaction logs detailing the execution states and outcomes of the nodes within the graph." (`APIDocument.md:24-27`)
- `injectValue(nodeId: string, result: ResultData): void` — "Injects a result into a specified node. This is used to manually set the result of a static node, allowing dependent nodes to proceed with execution." (`APIDocument.md:29-30`):
  - `nodeId: string`: "The ID of the static node into which the result is to be injected." (`APIDocument.md:31`)
  - `result: ResultData`: "The result to be injected into the specified node." (`APIDocument.md:32`)

## `Collaboration.md`: setup, PRs, style, workflow, ecosystem
Setup verbatim (`Collaboration.md:3-36`):
```sh
git clone git@github.com:receptron/graphai.git
yarn install
```
```sh
touch .env
echo "export OPENAI_API_KEY=<your-openai-api-key>" > .env
```
```sh
yarn run build
yarn run test
```
```sh
cd packages/samples/
yarn run sample ./src/tools/home.ts
```

| Step | Command / requirement | Citation |
|---|---|---|
| 1. Toolchain | Install **Git**, **Node.js (>=20.x)**, and **Yarn** | `Collaboration.md:3` |
| 2. Clone + install | `git clone git@github.com:receptron/graphai.git` + `yarn install` | `Collaboration.md:5-10` |
| 3. Secrets | Set `OPENAI_API_KEY` in `.env`; also `ANTHROPIC_API_KEY` for Claude | `Collaboration.md:12-20` |
| 4. Build + test | `yarn run build`, `yarn run test` | `Collaboration.md:22-29` |
| 5. Sample | `cd packages/samples/` + `yarn run sample ./src/tools/home.ts` | `Collaboration.md:31-36` |
| 6. Contribute | Run `yarn run format`; do not include `/lib` build files | `Collaboration.md:38-41` |

Contribution rules verbatim (`Collaboration.md:38-68`):
- Key principles: "1. Keep the core (Node and GraphAI classes) small and simple. 2. Enhance the platform by adding 'agents' (plugins). 3. Simple but effective test scripts make it easy to maintain." (`Collaboration.md:43-47`)
- PR guidelines: "Base your PR on the main branch.", "Keep PRs small and focused (one feature or fix per PR).", "Add clear descriptions for changes." (`Collaboration.md:50-53`)
- Code style: "Follow ESLint and Prettier rules.", "Do not use `any`.", "Avoid using `let`; prefer `const` whenever possible.", "Minimize type casting as much as possible." (`Collaboration.md:55-60`)
- Git workflow: "Do not use `--force`; progress with `merge`.", "In a monorepo setup, add only necessary npm dependencies to each package. All other dependencies should be added to the root `package.json`." (`Collaboration.md:62-66`)

Ecosystem pointers (`Collaboration.md:69-99`): "This repository includes the core of GraphAI and the tools provided as its basic functionality." (`Collaboration.md:69-70`); external repos are General Agents `GraphAI Agents` (`Collaboration.md:76-77`), Other Tools `GraphAI Utils` including Express, Cytoscape, and specialized agents/tools (`Collaboration.md:79-81`), `GraphAI Demo Web` (`Collaboration.md:83-84`), GUI tool `Grapys` (`Collaboration.md:86-87`), `GraphAI Agent Server` sample Express agent server (`Collaboration.md:89-90`), `Create GraphAI Agent` template generator (`Collaboration.md:92-93`), `GraphAI Validate` VS Code IntelliSense (`Collaboration.md:95-96`), and `GraphAI Visualizer` VS Code graph-data visualizer (`Collaboration.md:98-99`).

**Covers:** `.gitignore`, `.prettierrc`, `APIDocument.md`, `Collaboration.md`
