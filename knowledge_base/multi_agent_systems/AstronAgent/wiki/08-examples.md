[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# examples
**In one sentence:** `examples/` is a community-contributed gallery of reusable, importable Astron Agent workflow DSL exports, each shipped as a self-contained directory with metadata, DSL, and an optional preview plus a template and a dependency-free lint script.
## Key points
- `examples/` holds one self-contained kebab-case directory per example containing required `README.md` + `workflow.yml` and optional `preview.png`, distinct from enterprise case studies (examples/README.md:1-9).
- Each `workflow.yml` is an exported Astron DSL carrying `flowMeta` (name, description) and `flowData` (nodes/edges), and each `README.md` carries YAML frontmatter aligned to the gallery card schema (examples/README.md:29-33).
- Frontmatter requires `id` (unique, matching directory name), `title`, `description`, `category`, `features` (3–5 bullets), `author`, `dslVersion`, with optional `sourceUrl` and `event` (examples/README.md:38-52).
- `category` is restricted to `productivity | creative | learning | entertainment | health | finance | other`, and the docs site plans a filterable `/examples` card gallery grouped by `category` (examples/README.md:42,83-88).
- Contributions follow copy-`TEMPLATE`, replace `workflow.yml`/`preview.png`, fill metadata, scrub secrets, and open a PR with DCO sign-off (`git commit -s -m "examples: add <your-example-id>"`) (examples/README.md:59-69).
- Merge bar is: imports and runs on current Astron Agent, contains no secrets (live credentials rejected), has clear description with external dependencies, and uses a unique `id` matching the directory (examples/README.md:73-81).
- Exported DSLs must have secrets replaced with placeholders such as `YOUR_API_KEY` / `YOUR_APP_ID` / `YOUR_API_SECRET` before committing, since exports can embed keys, tokens, endpoints, OSS URLs, or phone numbers (examples/README.md:77-79; examples/TEMPLATE/workflow.yml:17-19).
- `examples/scripts/lint.mjs` enforces the contract dependency-free on Node >= 18 (non-zero exit on violation): README frontmatter checks, `id`-matches-directory, allowed `category`, non-empty `features`, `workflow.yml` has `flowData`/`flowMeta`, and no embedded secrets (examples/scripts/lint.mjs:1-14).
---
## Spec and contribution guide (`examples/README.md`)
Gallery layout (examples/README.md:15-27):
```
examples/
├── README.md                 # this file — spec + contribution guide
├── TEMPLATE/                 # copy this to start a new example
│   ├── README.md             # metadata (frontmatter) + description
│   └── workflow.yml          # the exported Astron DSL
└── <example-id>/
    ├── README.md             # required — metadata + how to use
    ├── workflow.yml          # required — exported workflow DSL (.yml)
    └── preview.png           # optional — screenshot of the canvas or result
```
Contribution steps (examples/README.md:59-69):
1. `cp -r examples/TEMPLATE examples/<your-example-id>` (examples/README.md:60)
2. Replace `workflow.yml` with exported DSL, optionally add `preview.png` (examples/README.md:61)
3. Edit `README.md` frontmatter + description (examples/README.md:62)
4. Scrub secrets (examples/README.md:63)
5. Open PR against `main` with `git checkout -b examples/<your-example-id>`, `git add`, `git commit -s -m "examples: add <your-example-id>"`, `git push` (examples/README.md:64-69)

Frontmatter schema (examples/README.md:38-52):
```yaml
---
id: ai-resume-assistant            # unique, kebab-case, matches the directory name
title: AI Resume Assistant         # display name
description: One-sentence summary of what the workflow does.
category: productivity             # productivity | creative | learning | entertainment | health | finance | other
features:                          # 3–5 short bullet points
  - Parses a resume into structured fields
  - Scores it against a target job description
  - Suggests concrete rewrites
author: your-github-handle         # GitHub username of the contributor
sourceUrl: ""                      # optional — blog post / video / discussion that explains it
dslVersion: v1                     # the DSL version the workflow was exported with
event: ""                          # optional — e.g. "Astron Training Camp · Cohort #1"
---
```
Body must cover what it does, nodes/skills used, external dependencies (models, plugins, knowledge bases), and how to import and run (examples/README.md:55-56). Chinese section restates the same rules: one directory per example, `workflow.yml` (required), `README.md` (required), `preview.png` (optional/recommended), copy-template flow, secret scrubbing to `YOUR_API_KEY`, and merge bar of importable, secret-free, documented, unique-`id` (examples/README.md:101-121).

## Starter template (`examples/TEMPLATE/`)
`examples/TEMPLATE/README.md` (44 lines) is the fill-in template with frontmatter defaults `id: my-example-id`, `title: My Example Workflow`, `category: productivity`, three `First/Second/Third thing it does` features, `author: your-github-handle`, `sourceUrl: ""`, `dslVersion: v1`, `event: ""` (examples/TEMPLATE/README.md:1-14), plus sections `What it does`, `How it works` (e.g. `start → LLM → knowledge retrieval → output`), `Dependencies` (`Models` e.g. Spark X1; `Plugins / skills`; `Knowledge bases`), `Import & run` (create workflow → **Import** → choose `workflow.yml`; fill scrubbed placeholders; run and adapt), and `Notes` (examples/TEMPLATE/README.md:16-44).
`examples/TEMPLATE/workflow.yml` (20 lines) is a placeholder comment only, documenting that an exported DSL looks like `flowMeta: {name, description, category: 10, dslVersion: v1}` + `flowData: {nodes: [...], edges: [...]}` and warning to replace API keys, tokens, endpoints, OSS URLs, phone numbers with `YOUR_API_KEY` (examples/TEMPLATE/workflow.yml:1-20):
```
#   flowMeta:
#     name: My Workflow
#     description: What it does.
#     category: 10
#     dslVersion: v1
#   flowData:
#     nodes: [ ... ]
#     edges: [ ... ]
```

## Shipped examples
| id / dir | title | category | features | deps / import |
|---|---|---|---|---|
| `ai-radio-podcast` (examples/ai-radio-podcast/README.md:1-8) | AI Radio Podcast Generator | `creative` (examples/ai-radio-podcast/README.md:5) | topic → structured script; ordered segments; TTS-voiced audio (examples/ai-radio-podcast/README.md:6-9) | Spark chat model (scrubbed) + text-to-speech, no KB; chain `start → LLM (script) → segmentation → TTS → output`; replace `YOUR_API_KEY`/`YOUR_API_SECRET`/`YOUR_APP_ID` (examples/ai-radio-podcast/README.md:21-30) |
| `english-essay-corrector` (examples/english-essay-corrector/README.md:1-8) | English Essay Corrector | `learning` (examples/english-essay-corrector/README.md:5) | grammar/spelling/word-choice checks; scored reasoning; rewrites (examples/english-essay-corrector/README.md:6-9) | Spark chat model only, no plugins/KB; flow `start → LLM → output` prompted as English writing examiner; replace `YOUR_APP_ID` (examples/english-essay-corrector/README.md:23-30) |
| `history-knowledge-qa` (examples/history-knowledge-qa/README.md:1-8) | History Knowledge Q&A Assistant | `learning` (examples/history-knowledge-qa/README.md:5) | open-ended global-history answers; ancient-to-modern coverage; example prompts + guided prologue (examples/history-knowledge-qa/README.md:6-9) | Spark chat model (scrubbed), no plugins/KB per README; `start → LLM` history-tutor prompt; replace `YOUR_APP_ID` (examples/history-knowledge-qa/README.md:23-30) |

Verbatim DSL evidence (untruncated portions only):
- All three `flowMeta` blocks set `dslVersion: v1` (examples/ai-radio-podcast/workflow.yml:7; examples/english-essay-corrector/workflow.yml:8; examples/history-knowledge-qa/workflow.yml:8).
- Essay corrector is minimal 3-node `node-start` → `spark-llm` → `node-end` with edges `customEdge` and end template `{{output}}` (examples/english-essay-corrector/workflow.yml:10-45,184-203); LLM `nodeParam` uses `template: "以下是学生的作文内容，请帮我批改并给出建议：\n\n{{input}}"`, `appId: YOUR_APP_ID`, `llmId: 454665064`, `domain: xminimaxm2`, `serviceId: xminimaxm2`, `url: https://maas-api.cn-huabei-1.xf-yun.com/v1/chat/completions`, `modelName: m2`, plus `systemTemplate` grading structure/grammar/vocabulary/logic and IELTS/CEFR estimate (examples/english-essay-corrector/workflow.yml:141-179).
- History QA visible DSL nodes include `node-start` (`AGENT_USER_INPUT`), `node-end` (`template: '{{output}}'`), `spark-llm::5a0d2719` (`Spark X1`, `url: wss://spark-api.xf-yun.com/v1/x1`, `appId: YOUR_APP_ID`), tool `plugin::b6a87c39` (`联网搜索_1`, `operationId: 聚合搜索-hL0CqmNi`, `appId: YOUR_APP_ID`), and `spark-llm::6206a73a` (`Spark Character`, `template` constraining output to ~400 chars ±30) (examples/history-knowledge-qa/workflow.yml:11-47,144-175,197-220,335-374).
- Radio podcast visible head shows `flowMeta: {name: AI电台播客生成, description: AI播客生成, category: 13, dslVersion: v1}` and `node-start`/`node-end` with end `template` rendering `{{output}}` cover image plus `<audio><source src="{{audio_url}}">` (examples/ai-radio-podcast/workflow.yml:1-7,11-47,223-234).

Truncated files (contents beyond visible excerpt not claimed): `examples/ai-radio-podcast/workflow.yml` (1334 lines; chunk notes ~30460 further characters cut) and `examples/history-knowledge-qa/workflow.yml` (745 lines; chunk notes ~12139 further characters cut).

## Lint script (`examples/scripts/lint.mjs`)
Dependency-free Node >= 18 checker over every `examples/<id>/` excluding `TEMPLATE` and `scripts` (examples/scripts/lint.mjs:12-21). Constants (examples/scripts/lint.mjs:21-32):
```js
const SKIP = new Set(["TEMPLATE", "scripts"]);
const REQUIRED = ["id", "title", "description", "category", "features", "author", "dslVersion"];
const CATEGORIES = new Set(["productivity","creative","learning","entertainment","health","finance","other"]);
```
Secret patterns rejecting live credentials but allowing `YOUR_*` placeholders (examples/scripts/lint.mjs:34-42):
```js
/^\s*apiKey:\s*(?!YOUR_)[A-Za-z0-9]{8,}/m,
/^\s*apiSecret:\s*(?!YOUR_)[A-Za-z0-9+/=]{8,}/m,
/^\s*appId:\s*(?!YOUR_)[A-Za-z0-9]{6,}/m,
/\bsk-[A-Za-z0-9]{16,}\b/,
/\bAKIA[0-9A-Z]{16}\b/,
/\bBearer\s+[A-Za-z0-9._-]{16,}\b/
```
Checks per directory: `README.md` exists with parseable frontmatter containing all `REQUIRED` non-empty fields; `fm.id === directory name`; `category ∈ CATEGORIES`; `workflow.yml` exists and matches `/flowData|flowMeta/`; no `SECRET_PATTERNS` hit (examples/scripts/lint.mjs:74-119). Reports `examples/<name>: <msg>`, exits 1 with `✗ examples lint failed (<n> issue(s) across <k> example(s))`, else prints `✓ examples lint passed (<k> example(s) checked).` (examples/scripts/lint.mjs:121-125). Frontmatter parser is minimal (key: value + indented `- ` lists) matching `^---\r?\n([\s\S]*?)\r?\n---` (examples/scripts/lint.mjs:44-71).

**Covers:** `examples/README.md`, `examples/TEMPLATE/README.md`, `examples/TEMPLATE/workflow.yml`, `examples/ai-radio-podcast/README.md`, `examples/ai-radio-podcast/workflow.yml` (partially truncated), `examples/english-essay-corrector/README.md`, `examples/english-essay-corrector/workflow.yml`, `examples/history-knowledge-qa/README.md`, `examples/history-knowledge-qa/workflow.yml` (partially truncated), `examples/scripts/lint.mjs`
