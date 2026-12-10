> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Examples
**In one sentence:** The `examples/` component provides a minimal runnable skill-plus-eval fixture that demonstrates how a SKILL.md, eval definition, CSV input, and runner YAML config fit together.
## Key points
- The component comprises 4 source files under `examples/`: a runner YAML, a SKILL.md, an evals JSON, and a CSV fixture (`examples/agent-skills-eval.yaml:1`, `examples/basic-skill/SKILL.md:1`, `examples/basic-skill/evals/evals.json:1`, `examples/basic-skill/evals/files/revenue.csv:1`).
- The runner config sets `root: ./examples` and `workspace: ./agent-skills-workspace` to scope execution to the examples tree (`examples/agent-skills-eval.yaml:1-2`).
- The runner config enables a baseline run (`baseline: true`) against `target: deepseek/deepseek-v4-flash-0731` with `judge: openai/gpt-4o-mini` via `baseUrl: https://openrouter.ai/api/v1` and `apiKeyEnv: OPENROUTER_API_KEY` (`examples/agent-skills-eval.yaml:3-7`).
- The runner config filters execution with `include: ["basic-skill"]`, `concurrency: 2`, `layout: iteration`, and `strict: true` (`examples/agent-skills-eval.yaml:8-12`).
- The runner config enables a titled report and pretty non-verbose logging, with deterministic `temperature: 0` for both target and judge (`examples/agent-skills-eval.yaml:13-23`).
- The `basic-skill` SKILL.md declares frontmatter `name: basic-skill`, `description: Summarize small CSV files and identify the highest revenue month`, `license: MIT`, `compatibility: Works with text-capable chat models`, and `metadata: {owner: example, domain: analytics}` (`examples/basic-skill/SKILL.md:1-8`).
- The eval `top-revenue-month` prompts `Use the attached CSV to identify the month with the highest revenue`, attaches `files: ["evals/files/revenue.csv"]`, and checks via `expected_output` and two `assertions` that the answer names February with value 18 (`examples/basic-skill/evals/evals.json:5-12`).
- The CSV fixture contains exactly three rows — January/12, February/18, March/15 — making February/18 the unambiguous expected winner (`examples/basic-skill/evals/files/revenue.csv:1-5`).
---
## Run config: examples/agent-skills-eval.yaml
Full 24-line YAML config (`examples/agent-skills-eval.yaml:1-24`):
```yaml
root: ./examples
workspace: ./agent-skills-workspace
baseline: true
target: deepseek/deepseek-v4-flash-0731
judge: openai/gpt-4o-mini
baseUrl: https://openrouter.ai/api/v1
apiKeyEnv: OPENROUTER_API_KEY
include:
  - "basic-skill"
concurrency: 2
layout: iteration
strict: true
report:
  enabled: true
  title: Example Agent Skills Report
logging:
  format: pretty
  verbose: false
  color: auto
targetParams:
  temperature: 0
judgeParams:
  temperature: 0
```
| Key | Value (`examples/agent-skills-eval.yaml:1-23`) |
|---|---|
| `root` | `./examples` |
| `workspace` | `./agent-skills-workspace` |
| `baseline` | `true` |
| `target` | `deepseek/deepseek-v4-flash-0731` |
| `judge` | `openai/gpt-4o-mini` |
| `baseUrl` | `https://openrouter.ai/api/v1` |
| `apiKeyEnv` | `OPENROUTER_API_KEY` |
| `include` | `["basic-skill"]` |
| `concurrency` | `2` |
| `layout` | `iteration` |
| `strict` | `true` |
| `report.enabled` | `true` |
| `report.title` | `Example Agent Skills Report` |
| `logging.format` | `pretty` |
| `logging.verbose` | `false` |
| `logging.color` | `auto` |
| `targetParams.temperature` | `0` |
| `judgeParams.temperature` | `0` |
## Skill definition: examples/basic-skill/SKILL.md
14-line skill with YAML frontmatter plus two instruction paragraphs (`examples/basic-skill/SKILL.md:1-14`):
```markdown
---
name: basic-skill
description: Summarize small CSV files and identify the highest revenue month.
license: MIT
compatibility: Works with text-capable chat models.
metadata:
  owner: example
  domain: analytics
---

When given a CSV file with monthly revenue, identify the month with the highest revenue and explain the result concisely.

Prefer a short answer with the winning month, the revenue value, and a one sentence rationale.
```
| Frontmatter field | Value (`examples/basic-skill/SKILL.md:2-7`) |
|---|---|
| `name` | `basic-skill` |
| `description` | `Summarize small CSV files and identify the highest revenue month.` |
| `license` | `MIT` |
| `compatibility` | `Works with text-capable chat models.` |
| `metadata.owner` | `example` |
| `metadata.domain` | `analytics` |
## Eval definition: examples/basic-skill/evals/evals.json
17-line JSON defining one eval for `skill_name: basic-skill` (`examples/basic-skill/evals/evals.json:1-17`):
```json
{
  "skill_name": "basic-skill",
  "evals": [
    {
      "id": "top-revenue-month",
      "name": "top revenue month",
      "prompt": "Use the attached CSV to identify the month with the highest revenue.",
      "files": ["evals/files/revenue.csv"],
      "expected_output": "The response identifies February as the highest revenue month with revenue of 18.",
      "assertions": [
        "The output names February as the highest revenue month.",
        "The output includes the value 18."
      ]
    }
  ]
}
```
| Eval field | Value (`examples/basic-skill/evals/evals.json:5-12`) |
|---|---|
| `id` | `top-revenue-month` |
| `name` | `top revenue month` |
| `prompt` | `Use the attached CSV to identify the month with the highest revenue.` |
| `files` | `["evals/files/revenue.csv"]` |
| `expected_output` | `The response identifies February as the highest revenue month with revenue of 18.` |
| `assertions[0]` | `The output names February as the highest revenue month.` |
| `assertions[1]` | `The output includes the value 18.` |
## Eval fixture: examples/basic-skill/evals/files/revenue.csv
5-line CSV with header plus three data rows (`examples/basic-skill/evals/files/revenue.csv:1-5`):
```csv
month,revenue
January,12
February,18
March,15
```
**Covers:** `examples/agent-skills-eval.yaml`, `examples/basic-skill/SKILL.md`, `examples/basic-skill/evals/evals.json`, `examples/basic-skill/evals/files/revenue.csv`
