[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The repository root defines packaging, runtime, formatting, lint, type-check, and contributor identity for `deer-workflow` — Bun plus strict TypeScript, Prettier/ESLint/lint-staged gates, path aliases, and bilingual entry docs.
## Key points
- `.gitignore` excludes build, test-cache, and local artifacts (`node_modules/`, `dist/`, `coverage/`, `.eslintcache`, `.DS_Store`, `*.log`) so only source is versioned (`.gitignore:1-6`).
- `.prettierignore` excludes `node_modules/`, `coverage/`, `dist/`, and `bun.lock` from formatting, while `.prettierrc.json` fixes style to `endOfLine: lf`, `printWidth: 80`, `semi: true`, `singleQuote: false`, `trailingComma: all` (`.prettierignore:1-4`, `.prettierrc.json:2-6`).
- `AGENTS.md` is the canonical contributor contract: it names the repo `deer-workflow` at `https://github.com/deerwork-ai/deer-workflow`, mandates Bun with strict TypeScript, publishes as `@deerwork-ai/deer-workflow` with CLI `deer-workflow`, and keeps `run` as execution and `create` as the Agent-backed generator (`AGENTS.md:1-5`, `AGENTS.md:10-24`).
- `AGENTS.md` pins Codex CLI as the default Agent runtime with `--agent codex|claude|pi` selection, a read-only sandbox, stdout-only source emission, JSON-Lines-on-stderr / TUI event routing, and `--input` / `--input-file` / stdin input precedence (`AGENTS.md:25-45`).
- `CLAUDE.md` contains only `@AGENTS.md`, delegating all Claude guidance to the shared contract instead of duplicating it (`CLAUDE.md:1`).
- `eslint.config.js` (Flat Config: `eslint.configs.recommended` + `tseslint.configs.recommended` + `eslint-config-prettier`, ignoring `coverage/**`, `dist/**`, `node_modules/**`, enforcing `@typescript-eslint/consistent-type-imports`) and `lint-staged.config.js` (`*.{js,mjs,cjs,ts}` → `eslint --fix --max-warnings=0` + `prettier --write`; `*.{json,md,yaml,yml}` → `prettier --write`) enforce the pre-commit gates (`eslint.config.js:1-29`, `lint-staged.config.js:2-5`).
- `tsconfig.json` targets `ESNext` with `module: Preserve`, `moduleResolution: bundler`, `strict: true`, `noEmit: true`, `noUncheckedIndexedAccess`, path aliases `@deerwork-ai/deer-workflow` → `./src/index.ts` and `@deerwork-ai/deer-workflow/*` → `./src/*/index.ts`, including only `examples/**/*.ts`, `src/**/*.ts`, `tests/**/*.ts` (`tsconfig.json:2-21`).
- `README.zh-CN.md` is the Simplified Chinese mirror of the English README: code-first Graph Engineering positioning, `bun install --global @deerwork-ai/deer-workflow` install, `create` → `run --input` quickstart, `deep-research` / `blog-writer` examples, `bun run check` gate, and MIT license (`README.zh-CN.md:13-16`, `README.zh-CN.md:48-76`, `README.zh-CN.md:99-132`).
---
## Root ignore and format config
Excludes generated and local files from version control and formatting, with one fixed style:

```gitignore
node_modules/
dist/
coverage/
.eslintcache
.DS_Store
*.log
```
`.gitignore:1-6`

```gitignore
node_modules/
coverage/
dist/
bun.lock
```
`.prettierignore:1-4`

```json
{
  "endOfLine": "lf",
  "printWidth": 80,
  "semi": true,
  "singleQuote": false,
  "trailingComma": "all"
}
```
`.prettierrc.json:1-7`

| Setting | Value |
|---|---|
| `endOfLine` | `lf` (`.prettierrc.json:2`) |
| `printWidth` | `80` (`.prettierrc.json:3`) |
| `semi` | `true` (`.prettierrc.json:4`) |
| `singleQuote` | `false` (`.prettierrc.json:5`) |
| `trailingComma` | `all` (`.prettierrc.json:6`) |

## AGENTS.md — contributor and runtime contract (truncated in chunk)
`AGENTS.md` (324 lines) is the source of truth for layout, commands, and public contracts; the chunk shows lines 1–~205 and notes truncation (`... (truncated, 7166 more characters)`), so content after the Agent-contract abort-handling section was cut and is not claimed here.

Verbatim anchors:

- Identity: `` `deer-workflow` is an open-source reimplementation of the Dynamic Workflow idea. The canonical repository is `https://github.com/deerwork-ai/deer-workflow`. `` (`AGENTS.md:1-3`)
- Runtime split: `The runtime keeps deterministic orchestration in TypeScript and delegates semantic work to replaceable Agent runtimes. The default Agent runtime is Codex CLI.` (`AGENTS.md:5`)
- Toolchain: `Use Bun for package management, scripts, tests, and process execution.` / `Use strict TypeScript.` (`AGENTS.md:10-11`)
- Packaging: `Publish the package as `@deerwork-ai/deer-workflow` while keeping the CLI command named `deer-workflow`.` (`AGENTS.md:13-14`)
- Install wording: `Document `bun install --global @deerwork-ai/deer-workflow` as the primary global CLI installation.` and `Never describe bare `bun install` as a global installation; in this repository it installs local development dependencies and Git hooks.` (`AGENTS.md:15-19`)
- Commands: `Keep `deer-workflow run` as the Workflow execution command.` and `Keep `deer-workflow create` as the Agent-backed generator.` with prompt-from-args-or-stdin, Skill at `skills/workflow-creator/SKILL.md`, and generated-source-only stdout (`AGENTS.md:20-24`)
- Agent selection: `Keep Codex as the default CLI Agent runtime. Let the `create` command select Codex, Claude Code, or Pi with `--agent codex|claude|pi`.` (`AGENTS.md:25-27`)
- I/O routing: `Route CLI Workflow events to stderr as JSON Lines when stderr is redirected.` with interactive TUI otherwise, final result on stdout, and `run --print` / `run -p` as the automation interface (`AGENTS.md:37-42`); input order `--input`, `--input-file`, then non-empty stdin, rejecting simultaneous `--input` + `--input-file` (`AGENTS.md:43-45`)
- Layout pins: CLI at `src/cli.ts` (`AGENTS.md:53`); agents in `src/agents/types.ts`, `src/agents/agent.ts`, `src/agents/codex-agent.ts`, `src/agents/pi-agent.ts`, re-export from `src/agents/index.ts` (`AGENTS.md:54-62`); flow/logging/events/runner types-plus-implementation split with tests mirrored under `tests/flow/`, `tests/logging/`, `tests/events/`, `tests/runner/` (`AGENTS.md:63-72`)
- Commands block (`AGENTS.md:149-159`):

```bash
bun install
bun run lint
bun run format:check
bun run prepare
bun run typecheck
bun test
bun run check
bun run dev -- create "Create a research Workflow"
```

Package scripts table (`AGENTS.md:164-177`):

| Script | Purpose |
|---|---|
| `bun run dev -- <args>` | Run the TypeScript CLI entry point directly and forward arguments to it. |
| `bun run lint` | Lint JavaScript and TypeScript without modifying files. |
| `bun run lint:fix` | Apply safe ESLint fixes. |
| `bun run format` | Format supported repository files with Prettier. |
| `bun run format:check` | Check Prettier formatting without modifying files. |
| `bun run lint:staged` | Run the pre-commit checks against Git-staged files. |
| `bun run prepare` | Install the repository-managed Husky hooks. |
| `bun test` | Run every test under the top-level `tests/` directory. |
| `bun run typecheck` | Type-check both `src/` and `tests/` without emitting files. |
| `bun run check` | Run type-checking, lint, format checks, and the complete test suite. |

Quality and agent-contract pins: ESLint Flat Config from `eslint.config.js` (`AGENTS.md:183`), Prettier as only formatter (`AGENTS.md:184`), `.husky/pre-commit` limited to `lint-staged` + project-wide `typecheck` (`AGENTS.md:186-187`), staged-file commands in `lint-staged.config.js` (`AGENTS.md:188`); `agent(prompt, options)` is a complete Agent Loop with schema constraining only the final response, parsed-JSON vs. text return, and per-run-over-constructor env merge (`AGENTS.md:191-201`).

## CLAUDE.md — delegation shim
Entire file:

```
@AGENTS.md
```
`CLAUDE.md:1`

## Lint and staged-file enforcement
Flat Config composition with Node globals and a single custom rule:

```js
import eslint from "@eslint/js";
import prettier from "eslint-config-prettier";
import globals from "globals";
import tseslint from "typescript-eslint";

export default tseslint.config(
  {
    ignores: ["coverage/**", "dist/**", "node_modules/**"],
  },
  eslint.configs.recommended,
  tseslint.configs.recommended,
  {
    files: ["**/*.{js,mjs,cjs,ts}"],
    languageOptions: {
      globals: {
        ...globals.node,
      },
    },
    rules: {
      "@typescript-eslint/consistent-type-imports": [
        "error",
        {
          prefer: "type-imports",
        },
      ],
    },
  },
  prettier,
);
```
`eslint.config.js:1-29` — ignores at `eslint.config.js:3`; rule at `eslint.config.js:18-23`.

```js
/** @type {import("lint-staged").Configuration} */
export default {
  "*.{js,mjs,cjs,ts}": ["eslint --fix --max-warnings=0", "prettier --write"],
  "*.{json,md,yaml,yml}": "prettier --write",
};
```
`lint-staged.config.js:1-6`

| Glob | Actions |
|---|---|
| `*.{js,mjs,cjs,ts}` | `eslint --fix --max-warnings=0`, `prettier --write` (`lint-staged.config.js:3`) |
| `*.{json,md,yaml,yml}` | `prettier --write` (`lint-staged.config.js:4`) |

## TypeScript config
```json
{
  "compilerOptions": {
    "target": "ESNext",
    "module": "Preserve",
    "moduleDetection": "force",
    "moduleResolution": "bundler",
    "baseUrl": ".",
    "paths": {
      "@deerwork-ai/deer-workflow": ["./src/index.ts"],
      "@deerwork-ai/deer-workflow/*": ["./src/*/index.ts"]
    },
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "noEmit": true,
    "types": ["bun"],
    "strict": true,
    "skipLibCheck": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitOverride": true
  },
  "include": ["examples/**/*.ts", "src/**/*.ts", "tests/**/*.ts"]
}
```
`tsconfig.json:1-21` — aliases at `tsconfig.json:8-11`; strictness at `tsconfig.json:15-19`.

## README.zh-CN.md — Chinese entry doc
133-line Simplified Chinese entry point linking to `README.md` (`README.zh-CN.md:1`), positioning TypeScript-as-plan with replaceable Agents (Codex default, Claude Code and Pi built in) and JSONL observability (`README.zh-CN.md:31-42`), quickstart via `bun install --global @deerwork-ai/deer-workflow` (`README.zh-CN.md:51-53`), `deer-workflow create "..." > workflow.ts` with `--agent claude | pi` option (`README.zh-CN.md:59-66`), `deer-workflow run ./workflow.ts --input '{...}'` with TUI vs. `--print | -p` JSON-per-line (`README.zh-CN.md:70-76`), `Deep Research` and `Blog Writer` examples (`README.zh-CN.md:82-85`), dev setup `git clone ... bun install` + `bun run dev -- --help` (`README.zh-CN.md:103-113`), `bun run check` gate (`README.zh-CN.md:119-121`), and MIT license (`README.zh-CN.md:132`).

**Covers:** `.gitignore`, `.prettierignore`, `.prettierrc.json`, `AGENTS.md` (visible portion; remainder truncated in chunk), `CLAUDE.md`, `eslint.config.js`, `lint-staged.config.js`, `README.zh-CN.md`, `tsconfig.json`
