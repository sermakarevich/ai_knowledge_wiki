> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Overview
**In one sentence:** `agent-skills-eval` is a test runner for Agent Skills that runs each eval twice — `with_skill` and `without_skill` — and has a judge model grade both outputs for a side-by-side report.
## Key points
- A test runner for [Agent Skills](https://agentskills.io): write a `SKILL.md`, drop in evals, and empirically test whether the skill improves the model (`README.md:9`, `README.md:11`).
- Core loop runs the same prompt twice — once `with_skill` loaded into context, once `without_skill` baseline — then a judge model grades both outputs (`README.md:32`).
- Quickstart is one CLI call pointing at a skills folder with `--target`, `--judge`, `--baseline`, `--strict`, producing a workspace with artifacts and a static HTML report (`README.md:41`, `README.md:48`).
- Each run writes `agent-skills-workspace/iteration-1/` with `meta.json`, `benchmark.json`, per-eval `with_skill/` and `without_skill/` outputs, and `report/index.html` (`README.md:51`).
- Judge grading is pass/fail with cited assertions, and the `--baseline` flag is what enables the comparison; without it only `with_skill` runs (`README.md:71`, `README.md:128`).
- Works out of the box with anything speaking the OpenAI chat API, plus deterministic tool-call assertions and portable JSON + JSONL artifacts (`README.md:73`, `README.md:75`).
- Implements the full agentskills.io spec: `SKILL.md` validation, `evals/evals.json`, official `iteration-N` layout, and frontmatter rules (`README.md:77`).
---
## Purpose and evaluation loop
Proves — rather than assumes — that a `SKILL.md` makes the agent better at the task, separated from any specific agent runtime (`README.md:30`, `README.md:34`).

Verbatim excerpt (`README.md:30`):
```md
[Agent Skills](https://agentskills.io) — the open standard from Anthropic for giving agents domain knowledge — make it easy to ship a `SKILL.md` and assume your agent is now better at the task. The hard part is *proving* it.

`agent-skills-eval` is the missing piece. It runs your skill against the same prompts twice — once `with_skill` loaded into context, once `without_skill` (baseline) — has a judge model grade both outputs, and gives you a side-by-side report. If the skill doesn't make a measurable difference, you'll see it. If it does, you have receipts.
```

## Quickstart and workspace layout
Point the CLI at a folder of skills with a target and judge model; open the HTML report for the evidence-backed answer (`README.md:41`, `README.md:62`).

Verbatim excerpt (`README.md:40`):
```bash
npx agent-skills-eval ./skills \
  --target gpt-4o-mini \
  --judge gpt-4o-mini \
  --baseline \
  --strict
```

Verbatim excerpt (`README.md:50`):
```text
agent-skills-workspace/
└── iteration-1/
    ├── meta.json            # run metadata
    ├── benchmark.json       # rolled-up pass/fail per skill
    ├── eval-basic/
    │   ├── with_skill/      # output, timing, judge grading
    │   └── without_skill/   # ↑ same, with the skill stripped
    └── report/
        └── index.html       # the visual report
```

Install options (`README.md:83`, `README.md:90`):
```bash
npm install agent-skills-eval
npx agent-skills-eval --help
```

## How it works
For every eval, the same prompt fans out to `with_skill` (SKILL.md in context) and `without_skill` (no skill), both hit the target model, and the judge scores each side against the same assertions (`README.md:97`, `README.md:128`).

Verbatim excerpt (`README.md:99`):
```text
                ┌─────────────────────────────┐
                │       same prompt           │
                └───────────────┬─────────────┘
                                │
                ┌───────────────┴─────────────┐
                ▼                             ▼
        ┌──────────────┐              ┌──────────────┐
        │ with_skill   │              │without_skill │
        │ SKILL.md in  │              │ baseline,    │
        │ context      │              │ no skill     │
        └──────┬───────┘              └──────┬───────┘
               │                             │
               ▼                             ▼
          target model                  target model
               │                             │
               ▼                             ▼
            output                        output
               │                             │
               └──────────┬──────────────────┘
                          ▼
                   ┌─────────────┐
                   │  judge      │  scores both against
                   │  model      │  the same assertions
                   └──────┬──────┘
                          ▼
                  pass / fail per side
```

The judge sees the eval's `expected_output` and `assertions` and grades each side independently (`README.md:128`).

## What you get
Feature matrix from the chunk (`README.md:68`):

| Capability | What it means |
|---|---|
| `with_skill` vs `without_skill` | Every eval runs both ways to show the lift from the skill (`README.md:70`) |
| Judge-graded outputs | Any chat model as judge; pass/fail with cited assertions (`README.md:71`) |
| TypeScript SDK + CLI | One-liner CLI for CI, full SDK for custom pipelines and providers (`README.md:72`) |
| OpenAI-compatible by default | OpenAI, Together, Groq, Anthropic via compat layers, local Llama servers (`README.md:73`) |
| Tool-call assertions | Deterministic checks for agents that call tools (`README.md:74`) |
| Portable artifacts | JSON + JSONL all the way down for diffing and dashboards (`README.md:75`) |
| Static HTML reports | Drop-in report site publishable anywhere (`README.md:76`) |
| Fully spec-compliant | `SKILL.md` validation, `evals/evals.json`, `iteration-N` layout, frontmatter rules (`README.md:77`) |

## YAML config and options reference
For anything beyond a quick command, drop `agent-skills-eval.yaml` at the project root; CLI flags always override config values (`README.md:134`, `README.md:173`).

Verbatim excerpt (`README.md:139`):
```yaml
# agent-skills-eval.yaml
root: ./skills
workspace: ./agent-skills-workspace
baseline: true
target: gpt-4o-mini
judge: gpt-4o-mini
baseUrl: https://api.openai.com/v1
apiKeyEnv: OPENAI_API_KEY
include:
  - "skills/**"
exclude:
  - "**/draft-*"
evalIds:
  - "basic"
concurrency: 4
layout: iteration
strict: true
report:
  enabled: true
  title: Agent Skills Report
logging:
  format: pretty   # pretty | jsonl | silent
  verbose: false
  color: auto
targetParams:
  temperature: 0
judgeParams:
  temperature: 0
```

```bash
OPENAI_API_KEY=... npx agent-skills-eval --config agent-skills-eval.yaml
```

`targetParams`, `judgeParams`, and `logging.snippetLength` are config-only; logging flags use `--log-format`, `--log-file`, `--verbose`, `--no-color`; report flags use `--report`, `--no-report`, `--report-title`, `--report-output` (`README.md:179`).

| Option | Type | Default | What it does |
|---|---|---|---|
| `root` | string | `.` | Directory scanned recursively for `SKILL.md` files (`README.md:187`) |
| `workspace` | string | `./agent-skills-workspace` | Output dir for per-eval outputs, `grading.json`, `benchmark.json`, `meta.json` (`README.md:188`) |
| `baseline` | boolean | `false` | `true` runs both `with_skill` and `without_skill`; `false` runs only `with_skill` (`README.md:189`) |
| `target` | string | `gpt-4o-mini` | Model under evaluation (`README.md:190`) |
| `judge` | string | value of `target` | Grading model; use a stronger one than `target` for reliability (`README.md:191`) |
| `baseUrl` | string | `OPENAI_BASE_URL` env, else required | Base URL of the OpenAI-compatible API (`README.md:192`) |
| `apiKeyEnv` | string | `OPENAI_API_KEY` | Env var holding the API key, never written to config (`README.md:193`) |
| `include` / `exclude` | string[] | all / none | Globs on skill paths; `exclude` applied after `include` (`README.md:194`, `README.md:195`) |
| `evalIds` | string[] | all cases | Select IDs within every skill; missing IDs fail the run (`README.md:196`) |
| `concurrency` | number | `4` | Eval cases run in parallel; must be positive integer (`README.md:197`) |
| `strict` | boolean | `false` | Validate each `SKILL.md` against the agentskills.io schema first (`README.md:198`) |
| `layout` | `flat` \| `iteration` | `iteration` | `iteration-N/` locally; with `CI=true` resets `iteration-1/`; `flat` overwrites (`README.md:199`) |
| `report` | boolean \| object | `true` | Toggles HTML report; object takes `enabled`, `title`, `output` (`README.md:200`) |
| `logging.format` | `pretty` \| `jsonl` \| `silent` | `pretty` | Console reporter vs machine-readable events vs suppressed progress (`README.md:204`) |
| `logging.verbose` | boolean | `false` | Full prompts/outputs instead of snippets, `pretty` only (`README.md:205`) |
| `logging.color` | boolean \| `auto` | `auto` | ANSI color: `auto` on TTY, `true`/`false` force it (`README.md:206`) |
| `logging.snippetLength` | number | `200` | Max inline snippet length in non-verbose `pretty` output (`README.md:207`) |
| `targetParams` / `judgeParams` | object | none | Inference params (e.g. `temperature`) passed through (`README.md:209`, `README.md:210`) |

Iterate on one case with repeatable `--eval-id` (`README.md:212`):
```bash
OPENAI_API_KEY=... npx agent-skills-eval --config agent-skills-eval.yaml --eval-id basic
```

## SDK and custom providers
Programmatic use covers CI pipelines, custom dashboards, and multi-skill rollups via `evaluateSkills` (`README.md:222`).

Verbatim excerpt (`README.md:225`):
```ts
import {
  OpenAICompatibleProvider,
  consoleReporter,
  evaluateSkills,
} from "agent-skills-eval";

const provider = new OpenAICompatibleProvider({
  baseUrl: "https://api.openai.com/v1",
  apiKey: process.env.OPENAI_API_KEY!,
  model: "gpt-4o-mini",
  providerName: "openai",
});

const result = await evaluateSkills({
  root: "./skills",
  workspace: "./agent-skills-workspace",
  baseline: true,
  concurrency: 4,
  workspaceLayout: "iteration",
  strict: true,
  target: { model: provider.model, provider },
  judge: { model: provider.model, provider },
  onEvent: consoleReporter(),
});
```

Stream events to JSONL (`README.md:253`):
```ts
import { jsonlReporter } from "agent-skills-eval";

const reporter = jsonlReporter({ file: "./events.jsonl" });

await evaluateSkills({ /* ... */ onEvent: reporter.onEvent });
await reporter.close();
```

Load YAML config programmatically (`README.md:266`):
```ts
import { loadConfigFile } from "agent-skills-eval";

const config = loadConfigFile("./agent-skills-eval.yaml");
```

Any backend works by implementing the `Provider` interface — five fields, one method (`README.md:276`):

Verbatim excerpt (`README.md:278`):
```ts
import type { Provider, ProviderResult } from "agent-skills-eval";

export const provider: Provider = {
  name: "my-provider",
  model: "my-model",
  async complete(prompt: string): Promise<ProviderResult> {
    return {
      provider: "my-provider",
      model: "my-model",
      output: "model output",
      latencyMs: 0,
      inputTokens: 0,
      outputTokens: 0,
      costUsd: 0,
    };
```

Note: the chunk truncates the custom-provider code block after the `costUsd` field, so the closing of `complete` and the object is not shown (`01-overview.md:295`).

## Macro components
Top-level decomposition listed in the chunk (`01-overview.md:295`): `.github/`, `docs/`, `examples/`, `src/`, `test/`, `top-level-files/`.

**Covers:** `README.md`
