[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# top-level-files
**In one sentence:** The top-level files define the repo's editor formatting rules, ignored build paths, locked npm dependency tree and package metadata, security reporting policy, and TypeScript compiler configuration.
## Key points
- `.editorconfig` sets `root = true` and enforces UTF-8, LF line endings, and trailing-whitespace trimming for all files (`.editorconfig:1`, `.editorconfig:4`, `.editorconfig:9`).
- `.editorconfig` mandates 2-space indentation with a final newline on every file (`.editorconfig:7-8`).
- `.gitignore` excludes `dist`, `node_modules`, `*.log`, and `agent-skills-workspace` from version control (`.gitignore:1-4`).
- `package-lock.json` pins the package as `agent-skills-eval@0.1.1` (MIT) with runtime dependencies `commander ^12.1.0` and `js-yaml ^4.3.2` and a `bin` entry at `dist/cli.js` (`package-lock.json:2-3`, `package-lock.json:12-13`, `package-lock.json:16-17`).
- `package-lock.json` declares dev dependencies on `@types/js-yaml`, `@types/node`, and `typescript ^7.0.2` with an `engines` requirement of `node >=18` (`package-lock.json:19-21`, `package-lock.json:23-24`).
- `SECURITY.md` limits security fixes to the latest published version and requires private reports (email or GitHub private reporting) with affected version, reproduction steps, and impact (`SECURITY.md:3-5`, `SECURITY.md:7-11`, `SECURITY.md:13-17`).
- `SECURITY.md` warns that the tool reads local skill files and sends prompts, file contents, and optional tool definitions to the model provider (`SECURITY.md:21-22`).
- `tsconfig.json` targets `ES2022` with `NodeNext` module resolution, `strict` mode, and `src/**/*.ts` compiled to `dist` from `src` root (`tsconfig.json:2`, `tsconfig.json:5-6`, `tsconfig.json:11-12`, `tsconfig.json:17`).
---
## .editorconfig
Verbatim excerpt:
```
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
indent_style = space
indent_size = 2
trim_trailing_whitespace = true
```

| Setting | Value |
|---|---|
| `root` | `true` (`.editorconfig:1`) |
| section | `[*]` — applies to all files (`.editorconfig:3`) |
| `charset` | `utf-8` (`.editorconfig:4`) |
| `end_of_line` | `lf` (`.editorconfig:5`) |
| `insert_final_newline` | `true` (`.editorconfig:6`) |
| `indent_style` | `space` (`.editorconfig:7`) |
| `indent_size` | `2` (`.editorconfig:8`) |
| `trim_trailing_whitespace` | `true` (`.editorconfig:9`) |

## .gitignore
Verbatim excerpt:
```
dist
node_modules
*.log
agent-skills-workspace
```
Each line is one ignore rule (`.gitignore:1-4`): build output (`dist`), installed dependencies (`node_modules`), logs (`*.log`), and the eval run workspace (`agent-skills-workspace`).

## package-lock.json
Lockfile header excerpt (verbatim):
```
{
  "name": "agent-skills-eval",
  "version": "0.1.1",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "agent-skills-eval",
      "version": "0.1.1",
      "license": "MIT",
      "dependencies": {
        "commander": "^12.1.0",
        "js-yaml": "^4.3.2"
      },
      "bin": {
        "agent-skills-eval": "dist/cli.js"
      },
      "devDependencies": {
        "@types/js-yaml": "^4.0.9",
        "@types/node": "^26.6.3",
        "typescript": "^7.0.2"
      },
      "engines": {
        "node": ">=18"
      },
      "funding": {
        "type": "github",
        "url": "https://github.com/sponsors/darkrishabh"
      }
    },
```

| Field | Value |
|---|---|
| `name` / `version` | `agent-skills-eval` / `0.1.1` (`package-lock.json:2-3`) |
| `lockfileVersion` / `requires` | `3` / `true` (`package-lock.json:4-5`) |
| `dependencies` | `commander ^12.1.0`, `js-yaml ^4.3.2` (`package-lock.json:12-13`) |
| `bin` | `agent-skills-eval: dist/cli.js` (`package-lock.json:16-17`) |
| `devDependencies` | `@types/js-yaml ^4.0.9`, `@types/node ^26.6.3`, `typescript ^7.0.2` (`package-lock.json:19-21`) |
| `engines` | `node >=18` (`package-lock.json:23-24`) |
| `funding` | `github / https://github.com/sponsors/darkrishabh` (`package-lock.json:26-27`) |

Truncated in chunk: `package-lock.json` (469 lines stated) was cut after the `node_modules/@typescript/typescript-win32-x64` entry — the chunk notes `... (truncated, 3188 more characters)` — so the remaining locked `node_modules/*` entries (including `commander`, `js-yaml`, and `undici-types` resolutions) are not visible and not described here.

## SECURITY.md
Verbatim excerpt:
```
# Security

## Supported Versions

Security fixes target the latest published version.

## Reporting A Vulnerability

Please do not open a public issue for a security report.

Email the maintainer or use GitHub private vulnerability reporting when it is enabled for the repository.

Include:

- Affected version or commit.
- Reproduction steps.
- Impact and whether credentials, local files, or model-provider traffic are exposed.

## Notes For Users

`agent-skills-eval` reads local skill files and sends prompts, selected file contents, and optional tool definitions to the configured model provider. Review skills and eval files before running them against sensitive workspaces or private data.
```
Policy claims: fixes target only the latest published version (`SECURITY.md:5`); no public issues for reports (`SECURITY.md:9`); contact via maintainer email or GitHub private reporting (`SECURITY.md:11`); required report fields are version/commit, steps, and impact including credential/file/traffic exposure (`SECURITY.md:15-17`); user caution covers prompts, file contents, and tool definitions sent to the provider (`SECURITY.md:21-22`).

## tsconfig.json
Verbatim excerpt:
```
{
  "compilerOptions": {
    "target": "ES2022",
    "lib": ["ES2022", "DOM"],
    "types": ["node"],
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "declaration": true,
    "sourceMap": true,
    "declarationMap": true,
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "skipLibCheck": true,
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true
  },
  "include": ["src/**/*.ts"]
}
```

| Option | Value |
|---|---|
| `target` / `lib` | `ES2022` / `["ES2022", "DOM"]` (`tsconfig.json:2-3`) |
| `types` | `["node"]` (`tsconfig.json:4`) |
| `module` / `moduleResolution` | `NodeNext` / `NodeNext` (`tsconfig.json:5-6`) |
| `declaration` / `sourceMap` / `declarationMap` | `true` / `true` / `true` (`tsconfig.json:7-9`) |
| `outDir` / `rootDir` | `dist` / `src` (`tsconfig.json:10-11`) |
| `strict` / `skipLibCheck` / `esModuleInterop` / `forceConsistentCasingInFileNames` | `true` / `true` / `true` / `true` (`tsconfig.json:12-15`) |
| `include` | `["src/**/*.ts"]` (`tsconfig.json:17`) |

**Covers:** `.editorconfig`, `.gitignore`, `package-lock.json`, `SECURITY.md`, `tsconfig.json`
