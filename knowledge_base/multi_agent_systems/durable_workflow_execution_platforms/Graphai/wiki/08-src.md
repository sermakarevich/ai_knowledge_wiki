> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Src
**In one sentence:** The `src/` directory holds two monorepo doc-generation scripts — one that expands `${...}` template includes into finished markdown docs and one that generates agent docs for all packages.
## Key points
- `src/` contains exactly 2 source files, `src/markdown.ts` and `src/monoRepoAgentDocs.ts`, both doc-generation tooling rather than runtime code (src/markdown.ts:1, src/monoRepoAgentDocs.ts:1).
- `src/markdown.ts` imports only `writeFileSync, readFileSync, existsSync` from `fs` for file template expansion (src/markdown.ts:1).
- `readYaml(filename: string)` resolves `__dirname + "/simple/" + filename` and parses it with `parse(yamlStr)` (src/markdown.ts:3–7).
- `rewrite(fromFile: string, toFile: string)` reads a template at `__dirname + "/../" + fromFile`, extracts every `${...}` tag with regex `/\${([^}]+)}/g`, and deduplicates tags via `Set` (src/markdown.ts:13–19).
- `rewrite` loads each referenced tag path with `existsSync`/`readFileSync` into a `files` map and substitutes them with `replaceAll("${" + tag + "}", files[tag])` before `writeFileSync` to `__dirname + "/../" + toFile` (src/markdown.ts:21–32).
- `src/markdown.ts` executes three fixed rewrites at load time: `docs/Tutorial.template.md` → `docs/guide/Tutorial.md`, `docs/Tutorial.ja.template.md` → `docs/ja/guide/Tutorial.md`, and `packages/graphai/README.template.md` → `packages/graphai/README.md` (src/markdown.ts:35–37).
- `src/monoRepoAgentDocs.ts` aggregates `* as packages` from `@graphai/agents` plus `fileReadAgent` from `@graphai/vanilla_node_agents` and calls `generateMonoDoc(base_path, { ...packages, fileReadAgent })` with `base_path` set to `__dirname + "/../docs/agentDocs/"` (src/monoRepoAgentDocs.ts:1–7).
---
## src/markdown.ts
Template-include expander for markdown docs. Key excerpts (verbatim):

```ts
import { writeFileSync, readFileSync, existsSync } from "fs";
```

```ts
const readYaml = (filename: string) => {
  const path = __dirname + "/simple/" + filename;
  const yamlStr = readFileSync(path, "utf8");
  const graph = parse(yamlStr);
  return graph;
};
```

```ts
const rewrite = (fromFile: string, toFile: string) => {
  const templateFile = __dirname + "/../" + fromFile;
  const templateText = readFileSync(templateFile, "utf8");

  const regex = /\${([^}]+)}/g;
  const templateMatch = [...templateText.matchAll(regex)];
  const tags = Array.from(new Set(templateMatch.map((a) => a[1])));
```

```ts
  const files = {};
  tags.forEach((tag) => {
    if (existsSync(__dirname + "/../" + tag)) {
      files[tag] = readFileSync(__dirname + "/../" + tag, "utf8");
    }
  });
  const docText = Object.keys(files).reduce((tmp, tag) => {
    return tmp.replaceAll("${" + tag + "}", files[tag]);
  }, templateText);

  const writeFile = __dirname + "/../" + toFile;
  writeFileSync(writeFile, docText);
};
```

Exact parameters:

| Function | Parameter | Meaning |
|---|---|---|
| `readYaml` | `filename: string` | Basename resolved under `__dirname + "/simple/"` then parsed (src/markdown.ts:3) |
| `rewrite` | `fromFile: string` | Template path relative to repo root via `__dirname + "/../"` (src/markdown.ts:13) |
| `rewrite` | `toFile: string` | Output path relative to repo root via `__dirname + "/../"` (src/markdown.ts:13) |

Fixed invocations executed at load (src/markdown.ts:35–37):

| `fromFile` | `toFile` |
|---|---|
| `docs/Tutorial.template.md` | `docs/guide/Tutorial.md` |
| `docs/Tutorial.ja.template.md` | `docs/ja/guide/Tutorial.md` |
| `packages/graphai/README.template.md` | `packages/graphai/README.md` |

## src/monoRepoAgentDocs.ts
Monorepo agent-doc generator. Full excerpt (verbatim):

```ts
import * as packages from "@graphai/agents";
import { fileReadAgent } from "@graphai/vanilla_node_agents";
import { generateMonoDoc } from "@receptron/agentdoc"

const main = () => {
  const base_path = __dirname + "/../docs/agentDocs/";
  generateMonoDoc(base_path, { ...packages, fileReadAgent });
};

main();
```

Behavior:

| Item | Value |
|---|---|
| Agent set | `{ ...packages, fileReadAgent }` — all `@graphai/agents` exports plus `fileReadAgent` (src/monoRepoAgentDocs.ts:7) |
| Output dir | `base_path = __dirname + "/../docs/agentDocs/"` (src/monoRepoAgentDocs.ts:6) |
| Generator | `generateMonoDoc` from `@receptron/agentdoc` (src/monoRepoAgentDocs.ts:3) |
| Entry | `main()` invoked unconditionally at load (src/monoRepoAgentDocs.ts:10) |

**Covers:** `src/markdown.ts`, `src/monoRepoAgentDocs.ts`
